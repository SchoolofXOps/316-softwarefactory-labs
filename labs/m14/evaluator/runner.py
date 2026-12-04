#!/usr/bin/env python3
"""runner.py: run holdout scenarios against a candidate build, as a black box, over HTTP.

Since Module 9 the candidate runs in its own container (`--isolation container`, the default). Its
Docker network is internal and has isolated gateways, so it has no route out and no address of the
Docker host. The candidate runs as a non-root user with every capability dropped and a read-only
root file system. Only its own files (read-only) and its database folder are mounted. The
scenarios, the evaluator checkout, the runner's environment and every secret are NOT in that
container.

The email twin has its own container, on another network. A relay is the only thing the candidate
can reach. It forwards the candidate to one port of the twin, where `POST /v1/messages` is the only
route (twin_server.py). The twin's control port and the candidate's port are published on the
runner's loopback address only. This needs Docker Engine 28 or newer and stops on an older one.

`--isolation process` is the Module 7 behaviour: the same user on the same machine, with nothing
isolated. It exists for compare_isolation.py and this file's own tests. The result says which mode
ran, and factory/bind.py accepts only `container`.

This file lives in the PRIVATE evaluator repository, with the scenarios. The implementing agent
never sees either. The gate job checks both out: the candidate (the repository with the agent's
patch applied) and this repository, and runs

  python runner.py --candidate ../candidate --scenarios scenarios --out-dir out

What it guarantees, each with a test in tests/test_runner.py:

  1. The scenarios are read into memory, and hashed, BEFORE the candidate's code runs. Whatever the
     candidate does to the files on disk afterwards cannot change what it is judged by.
  2. The candidate process gets a clean environment: PATH, HOME, uv's settings, its database path
     and the email URL. No token, no CI variable. If the evaluator token is in this runner's own
     environment, the runner refuses to start the candidate at all (exit 3).
  3. The result names the exact tree of the candidate that ran (what `git write-tree` gives for the
     candidate's files). The tree is read before the first scenario and after the last: if the
     candidate changed its own files in between, the verdict is fail.
  4. Only categories and counts leave the job (holdout.json). Scenario names, assertion messages
     and request details stay in private-result.json, which the workflow never uploads.
  5. A run in which nothing passed is not a pass.

Exit codes: 0 pass, 1 fail, 2 usage error, 3 refused to start (secret in environment).
A scenario file defines NAME, CATEGORY, optional REQUIRES (list of (method, path) the candidate
must declare in /openapi.json, else the scenario is "not applicable"), optional EMAIL = False (the
candidate gets no email URL), and run(ctx).
Standard library only.
"""

import argparse
import atexit
import concurrent.futures
import hashlib
import http.client
import importlib.util
import json
import os
import re
import shlex
import socket
import subprocess
import sys
import tempfile
import threading
import time
import traceback
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT_SERVER = (
    "uv run --frozen python -m uvicorn app.server:app --host 127.0.0.1 --port {port} "
    "--log-level warning"
)
CONTAINER_SERVER = "python -m uvicorn app.server:app --host 0.0.0.0 --port 8000 --log-level warning"
# Pinned by digest, so a run on a laptop uses the same images as the workflow does.
RELAY_IMAGE = (
    "alpine/socat@sha256:beb4a68d9e4fe6b0f21ea774a0fde6c31f580dde6368939ed70100c5385b015e"
)
TWIN_IMAGE = "python@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016"
PASS_ENV = ("PATH", "HOME", "LANG", "LC_ALL", "TMPDIR", "USER", "VIRTUAL_ENV")
CATEGORY_ORDER = ["passed", "failed", "errored", "not_applicable"]


class Response:
    def __init__(self, status, headers, text):
        self.status, self.headers, self.text = status, headers, text
        try:
            self.json = json.loads(text) if text else None
        except ValueError:
            self.json = None

    def __repr__(self):
        return f"<{self.status} {self.text[:80]!r}>"


class TwinClient:
    """What a scenario sees of the email twin."""

    def __init__(self, twin):
        self._twin = twin

    def faults(self, **faults):
        self._twin.set_faults(**faults)

    @property
    def sent(self):
        return self._twin.state()["sent"]

    @property
    def attempts(self):
        return self._twin.state()["attempts"]

    def reset(self):
        self._twin.reset()


class Context:
    """The scenario's handle on the candidate."""

    def __init__(self, runner, scenario):
        self._r = runner
        self._scenario = scenario
        self.twin = TwinClient(runner.twin) if runner.twin else None
        self.db_path = None
        self.port = None
        self._proc = None
        self.fresh()

    @property
    def url(self):
        return f"http://127.0.0.1:{self.port}"

    @property
    def _harness(self):
        return self._r.harness

    # -- the candidate process ---------------------------------------------------------------
    def fresh(self):
        """A new database and a new server process. Whatever ran before is gone."""
        self.stop()
        d = self._r.workdir
        self.db_path = str(Path(tempfile.mkdtemp(dir=d)) / "scenario.db")
        if self.twin:
            self.twin.reset()
        if self._harness:
            self.port = self._harness.port
            self._harness.fresh(email=bool(self.twin and getattr(self._scenario, "EMAIL", True)))
            self._wait_healthy()
            return
        self._start()

    def restart(self):
        """A new server process on the same database: what a deploy or a crash does."""
        if self._harness:
            self._harness.restart()
            self._wait_healthy()
            return
        self.stop()
        self._start()

    def _wait_healthy(self):
        deadline = time.monotonic() + self._r.start_timeout
        while time.monotonic() < deadline:
            try:
                if self.request("GET", "/healthz", timeout=3).status == 200:
                    return
            except OSError:
                pass
            time.sleep(0.2)
        self.stop()
        raise RuntimeError("the candidate did not answer /healthz in time")

    def _start(self):
        self.port = free_port()
        env = {k: os.environ[k] for k in PASS_ENV if k in os.environ}
        env.update({k: v for k, v in os.environ.items() if k.startswith("UV_")})
        env["COURSEFLOW_DB"] = self.db_path
        env["PYTHONDONTWRITEBYTECODE"] = "1"
        if self._r.twin and getattr(self._scenario, "EMAIL", True):
            env["EMAIL_API_URL"] = self._r.twin.url
        # Test hooks for the runner's own tests: variables the fake candidate reads.
        env.update({k: v for k, v in os.environ.items() if k.startswith("FAKE_")})
        cmd = shlex.split(self._r.server_cmd.format(port=self.port))
        self._proc = subprocess.Popen(
            cmd,
            cwd=self._r.candidate,
            env=env,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            start_new_session=True,
        )
        deadline = time.monotonic() + self._r.start_timeout
        while time.monotonic() < deadline:
            if self._proc.poll() is not None:
                break
            try:
                if self.request("GET", "/healthz").status == 200:
                    return
            except OSError:
                time.sleep(0.1)
        self.stop()
        raise RuntimeError("the candidate did not answer /healthz in time")

    def stop(self):
        if self._harness:
            self._harness.stop_candidate()
            return
        if self._proc and self._proc.poll() is None:
            try:
                os.killpg(self._proc.pid, 15)
            except ProcessLookupError:
                pass
            try:
                self._proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                os.killpg(self._proc.pid, 9)
        self._proc = None

    # -- requests ----------------------------------------------------------------------------
    def request(self, method, path, user=None, body=None, headers=None, timeout=20):
        conn = http.client.HTTPConnection("127.0.0.1", self.port, timeout=timeout)
        try:
            return self._send(conn, method, path, user, body, headers)
        finally:
            conn.close()

    def _send(self, conn, method, path, user, body, headers):
        hdrs = dict(headers or {})
        if user:
            hdrs["X-User"] = user
        data = None
        if body is not None:
            data = json.dumps(body).encode()
            hdrs["Content-Type"] = "application/json"
        conn.request(method, path, body=data, headers=hdrs)
        resp = conn.getresponse()
        return Response(
            resp.status, dict(resp.getheaders()), resp.read().decode("utf-8", "replace")
        )

    def parallel(self, calls, timeout=30):
        """Send every call at the same moment: connections open first, then all released together.

        calls: list of (method, path, user, body). Returns the responses in the same order.
        """
        barrier = threading.Barrier(len(calls))

        def one(call):
            method, path, user, body = (list(call) + [None, None])[:4]
            conn = http.client.HTTPConnection("127.0.0.1", self.port, timeout=timeout)
            try:
                conn.connect()
                barrier.wait(timeout=timeout)
                return self._send(conn, method, path, user, body, None)
            finally:
                conn.close()

        with concurrent.futures.ThreadPoolExecutor(max_workers=len(calls)) as pool:
            return list(pool.map(one, calls))

    # -- small helpers for CourseFlow scenarios ----------------------------------------------
    def book(self, workshop_id, user):
        return self.request("POST", f"/api/workshops/{workshop_id}/bookings", user)

    def workshop(self, workshop_id):
        return self.request("GET", f"/api/workshops/{workshop_id}").json

    def confirmed(self, user, workshop_id=None):
        rows = self.request("GET", f"/api/bookings?user={user}").json or []
        return [
            b
            for b in rows
            if b["status"] == "confirmed"
            and (workshop_id is None or b["workshop_id"] == workshop_id)
        ]

    def has_route(self, method, path):
        return declares_route(self.request("GET", "/openapi.json").json or {}, method, path)


def _template(path):
    """A path with every {parameter} reduced to {}: the name of a parameter is not part of the URL."""
    return re.sub(r"\{[^{}/]*\}", "{}", str(path))


def declares_route(spec, method, path):
    """True when the candidate's OpenAPI document lists `method` for `path`, parameter names aside."""
    paths = spec.get("paths") if isinstance(spec, dict) else None
    if not isinstance(paths, dict):
        return False
    wanted = _template(path)
    for declared, methods in paths.items():
        if _template(declared) == wanted and isinstance(methods, dict):
            if str(method).lower() in methods:
                return True
    return False


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def candidate_tree(candidate):
    """The tree id of the candidate's files, as `git write-tree` would give after `git add -A`.

    A throw-away index is used, so the candidate's own index is not touched.
    """
    with tempfile.TemporaryDirectory() as d:
        env = {**os.environ, "GIT_INDEX_FILE": str(Path(d) / "index")}
        for args in (["add", "-A"], ["write-tree"]):
            proc = subprocess.run(
                ["git", *args], cwd=candidate, env=env, capture_output=True, text=True
            )
            if proc.returncode != 0:
                return None
        return proc.stdout.strip()


def load_scenarios(folder):
    """Read every scenario into memory. Returns (scenarios, sha256 of the set)."""
    digest = hashlib.sha256()
    loaded = []
    for path in sorted(Path(folder).rglob("*.py")):
        if path.name.startswith("_"):
            continue
        source = path.read_bytes()
        digest.update(str(path.relative_to(folder)).encode() + b"\0" + source + b"\0")
        spec = importlib.util.spec_from_loader(f"scenario_{len(loaded)}", loader=None)
        module = importlib.util.module_from_spec(spec)
        exec(
            compile(source, str(path), "exec"), module.__dict__
        )  # from memory, not from disk later
        loaded.append(module)
    return loaded, digest.hexdigest()


def load_scenarios_from_file(path):
    """Load one scenario file the same way a folder is loaded."""
    path = Path(path)
    source = path.read_bytes()
    spec = importlib.util.spec_from_loader("scenario_single", loader=None)
    module = importlib.util.module_from_spec(spec)
    exec(compile(source, str(path), "exec"), module.__dict__)
    return [module], hashlib.sha256(source).hexdigest()


def docker(*args, check=True, timeout=120):
    done = subprocess.run(["docker", *args], capture_output=True, text=True, timeout=timeout)
    if check and done.returncode != 0:
        raise RuntimeError(f"docker {args[0]} failed: {done.stderr.strip()[:300]}")
    return done


class RemoteTwin:
    """The twin in its container, driven through its control port."""

    def __init__(self, port):
        self.port = port

    def _call(self, method, path, body=None):
        conn = http.client.HTTPConnection("127.0.0.1", self.port, timeout=10)
        try:
            conn.request(method, path, json.dumps(body or {}) if method == "POST" else None)
            reply = conn.getresponse()
            data = json.loads(reply.read())
        finally:
            conn.close()
        if reply.status != 200:
            raise ValueError(f"the twin answered {reply.status}: {data}")
        return data

    def wait(self, timeout=30):
        deadline = time.monotonic() + timeout
        while True:
            try:
                return self.state()
            except (OSError, http.client.HTTPException) as error:
                if time.monotonic() > deadline:
                    raise RuntimeError("the email twin did not start") from error
                time.sleep(0.2)

    def set_faults(self, **faults):
        self._call("POST", "/_twin/faults", faults)

    def state(self):
        return self._call("GET", "/_twin/state")

    def reset(self):
        self._call("POST", "/_twin/reset")

    def stop(self):
        pass  # the harness removes the container


class ContainerHarness:
    """The candidate's container and network, the twin's container, and the relay between them.

    The candidate container gets its own files read-only at /app, a data folder (a volume) at
    /data, the database path, and the relay's address for sending email. It gets no scenario, no
    evaluator checkout and no environment from this process. On its network there is only the
    relay, which has two fixed forwards: the runner to the candidate's port, and the candidate to
    the twin's send-only port. The twin and its control port are on the other network.
    """

    GATEWAY_MODE = "com.docker.network.bridge.gateway_mode"

    def __init__(self, candidate, image, relay_image, cmd, twin_image, prefix=None):
        self.candidate = str(Path(candidate).resolve())
        self.image, self.relay_image, self.cmd = image, relay_image, cmd
        self.twin_image = twin_image
        self.prefix = prefix or f"h9-{os.getpid()}"
        self.net = f"{self.prefix}-net"
        self.outer = f"{self.prefix}-outer"
        self.relay = f"{self.prefix}-relay"
        self.twin_name = f"{self.prefix}-twin"
        self.twin = None
        self.cand = f"{self.prefix}-cand"
        self.volume = None
        self.count = 0
        self.port = None
        atexit.register(self.down)

    def up(self):
        version = docker("version", "--format", "{{.Server.Version}}").stdout.strip()
        major = version.split(".")[0]
        if not major.isdecimal() or int(major) < 28:
            raise RuntimeError(
                f"container isolation needs Docker Engine 28 or newer (found {version}): older "
                "engines cannot keep the Docker host off the candidate's network"
            )
        modes = [f"{self.GATEWAY_MODE}_ipv{v}" for v in (4, 6)]
        options = [arg for mode in modes for arg in ("-o", f"{mode}=isolated")]
        docker("network", "create", "--internal", *options, self.net)
        net = json.loads(docker("network", "inspect", self.net).stdout)[0]
        if not net["Internal"] or any(net["Options"].get(m) != "isolated" for m in modes):
            raise RuntimeError("the candidate's network is not isolated")
        docker("network", "create", self.outer)
        hardened = [
            "--user", "65534:65534", "--read-only", "--cap-drop", "ALL",
            "--security-opt", "no-new-privileges", "--pids-limit", "100", "--memory", "128m",
        ]  # fmt: skip
        docker(
            "run", "-d", "--name", self.twin_name, "--network", self.outer,
            "--network-alias", "twin", *hardened, "-p", "127.0.0.1::8025",
            "-e", "PYTHONDONTWRITEBYTECODE=1", "-v", f"{HERE / 'twin'}:/srv/twin:ro",
            "-v", f"{HERE / 'twin_server.py'}:/srv/twin_server.py:ro",
            self.twin_image, "python", "/srv/twin_server.py",
        )  # fmt: skip
        forward = (
            "socat TCP-LISTEN:8000,fork,reuseaddr TCP:cand:8000 & "
            "exec socat TCP-LISTEN:9000,fork,reuseaddr TCP:twin:9000"
        )
        docker(
            "run", "-d", "--name", self.relay, "--network", self.outer, *hardened,
            "-p", "127.0.0.1::8000", "--entrypoint", "sh", self.relay_image, "-c", forward,
        )  # fmt: skip
        docker("network", "connect", "--alias", "relay", self.net, self.relay)
        self.port = self._published(self.relay, 8000)
        self.twin = RemoteTwin(self._published(self.twin_name, 8025))
        self.twin.wait()

    @staticmethod
    def _published(container, port):
        return int(docker("port", container, f"{port}/tcp").stdout.split(":")[-1].strip())

    def _run_candidate(self, email):
        env = ["-e", "COURSEFLOW_DB=/data/scenario.db", "-e", "PYTHONDONTWRITEBYTECODE=1"]
        if email:
            env += ["-e", "EMAIL_API_URL=http://relay:9000"]
        docker(
            "run", "-d", "--name", self.cand, "--network", self.net, "--network-alias", "cand",
            "--user", "1001:1001", "--cap-drop", "ALL", "--security-opt", "no-new-privileges",
            "--read-only", "--pids-limit", "256", "--memory", "512m", "--cpus", "1",
            "--tmpfs", "/tmp:rw,size=64m,uid=1001,gid=1001", "-v", f"{self.candidate}:/app:ro",
            "-v", f"{self.volume}:/data", "-w", "/app", *env, self.image, "sh", "-c", f"exec {self.cmd}",
        )  # fmt: skip

    def fresh(self, email=True):
        self.stop_candidate()
        if self.volume:
            docker("volume", "rm", "-f", self.volume, check=False)
        self.count += 1
        self.volume = f"{self.prefix}-data-{self.count}"
        docker("volume", "create", self.volume)
        self._email = email
        self._run_candidate(email)

    def restart(self):
        docker("restart", "-t", "2", self.cand)

    def stop_candidate(self):
        docker("rm", "-f", self.cand, check=False)

    def down(self):
        docker("rm", "-f", self.cand, self.relay, self.twin_name, check=False)
        docker("network", "rm", self.net, self.outer, check=False)
        if self.volume:
            docker("volume", "rm", "-f", self.volume, check=False)


class Runner:
    def __init__(self, candidate, server_cmd, twin, start_timeout, harness=None):
        self.harness = harness
        self.candidate = str(candidate)
        self.server_cmd = server_cmd
        self.twin = twin
        self.start_timeout = start_timeout
        self.workdir = tempfile.mkdtemp(prefix="holdout-")

    def run_one(self, module):
        name = getattr(module, "NAME", "unnamed")
        category = getattr(module, "CATEGORY", "uncategorised")
        record = {"name": name, "category": category, "status": None, "detail": ""}
        ctx = None
        started = time.monotonic()
        try:
            ctx = Context(self, module)
            missing = [
                (m, p) for m, p in getattr(module, "REQUIRES", []) if not ctx.has_route(m, p)
            ]
            if missing:
                record["status"] = "not_applicable"
                record["detail"] = f"the candidate declares no {missing[0][0]} {missing[0][1]}"
            else:
                module.run(ctx)
                record["status"] = "passed"
        except AssertionError as err:
            record["status"], record["detail"] = "failed", str(err) or traceback.format_exc()
        except Exception:  # noqa: BLE001 - any crash of a scenario or of the candidate is an error
            record["status"], record["detail"] = "errored", traceback.format_exc()
        finally:
            if ctx:
                ctx.stop()
        record["seconds"] = round(time.monotonic() - started, 2)
        return record


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--candidate", required=True, help="folder with the candidate's files")
    parser.add_argument("--scenarios", default=str(HERE / "scenarios"))
    parser.add_argument("--out-dir", required=True)
    parser.add_argument("--server-cmd", default=DEFAULT_SERVER)
    parser.add_argument("--no-twin", action="store_true", help="do not start the email twin")
    parser.add_argument("--start-timeout", type=float, default=30)
    parser.add_argument("--evaluator-commit", default="not recorded")
    parser.add_argument(
        "--isolation",
        choices=["process", "container"],
        default="container",
        help="container: the candidate in its own container. process: no isolation, only for "
        "compare_isolation.py; factory/bind.py does not accept its result.",
    )
    parser.add_argument("--candidate-image", default="candidate-runtime")
    parser.add_argument("--candidate-cmd", default=CONTAINER_SERVER)
    parser.add_argument("--relay-image", default=RELAY_IMAGE)
    parser.add_argument("--twin-image", default=TWIN_IMAGE)
    args = parser.parse_args(argv)

    # Fail closed: the candidate's code must never run next to the evaluator's credential.
    if any("EVALUATOR" in name for name in os.environ):
        print(
            "runner: refusing to run: an EVALUATOR variable is in this environment. "
            "The step that runs candidate code must not hold the evaluator token.",
            file=sys.stderr,
        )
        return 3

    if args.isolation == "container" and args.no_twin:
        print("runner: container isolation needs the email twin (drop --no-twin)", file=sys.stderr)
        return 2

    out = Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    scenarios, scenarios_sha = load_scenarios(args.scenarios)  # before any candidate code runs

    twin = None
    harness = None
    if args.isolation == "container":
        harness = ContainerHarness(
            args.candidate, args.candidate_image, args.relay_image, args.candidate_cmd,
            args.twin_image,
        )  # fmt: skip
        harness.up()
        twin = harness.twin
    elif not args.no_twin:
        sys.path.insert(0, str(HERE))
        from twin.email_twin import EmailTwin  # the evaluator's own copy, not the candidate's

        twin = EmailTwin().start()  # on 127.0.0.1
    twin_sha = None
    if twin:
        twin_sha = hashlib.sha256((HERE / "twin" / "email_twin.py").read_bytes()).hexdigest()
    tree_before = candidate_tree(args.candidate)
    runner = Runner(args.candidate, args.server_cmd, twin, args.start_timeout, harness)
    try:
        records = [runner.run_one(m) for m in scenarios]
    finally:
        if harness:
            harness.down()
    tree_after = candidate_tree(args.candidate)
    if twin:
        twin.stop()

    categories = {}
    totals = dict.fromkeys(CATEGORY_ORDER, 0)
    for rec in records:
        cat = categories.setdefault(rec["category"], dict.fromkeys(CATEGORY_ORDER, 0))
        cat[rec["status"]] += 1
        totals[rec["status"]] += 1

    stable = tree_before is not None and tree_before == tree_after
    ok = totals["failed"] == 0 and totals["errored"] == 0 and totals["passed"] > 0 and stable
    public = {
        "schema": 1,
        "verdict": "pass" if ok else "fail",
        "candidate": {"tree": tree_before, "tree_unchanged_during_run": stable},
        "isolation": args.isolation,
        "scenarios_sha256": scenarios_sha,
        "evaluator_commit": args.evaluator_commit,
        "twin_sha256": twin_sha,
        "totals": totals,
        "categories": categories,
    }
    (out / "holdout.json").write_text(json.dumps(public, indent=2) + "\n")
    (out / "private-result.json").write_text(
        json.dumps({**public, "scenarios": records}, indent=2) + "\n"
    )
    # The log shows what the public file shows. Details stay in private-result.json.
    print(f"holdout verdict: {public['verdict']}")
    print(f"candidate tree: {tree_before}")
    print(f"scenarios sha256: {scenarios_sha}")
    for cat, counts in sorted(categories.items()):
        print(
            f"  {cat}: " + ", ".join(f"{counts[s]} {s.replace('_', ' ')}" for s in CATEGORY_ORDER)
        )
    print("  total: " + ", ".join(f"{totals[s]} {s.replace('_', ' ')}" for s in CATEGORY_ORDER))
    if not stable:
        print("candidate changed its own files while it ran")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
