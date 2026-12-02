"""Candidate isolation: the candidate runs in its own container and cannot see the scenarios.

Runs in the evaluator repository (it needs twin/email_twin.py next to runner.py) and needs Docker.
Before (--isolation process, the Module 7 behaviour) the stand-in candidate reads the canary
scenario file. After (--isolation container) it cannot, and the scenarios that need the email twin
and a restart still pass through the relay.
"""

import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parents[1]
RUNNER = HERE / "runner.py"
ISO = HERE / "isolation"
PY_IMAGE = "python@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016"
RELAY = "alpine/socat@sha256:beb4a68d9e4fe6b0f21ea774a0fde6c31f580dde6368939ed70100c5385b015e"
TEST_IMAGE = "t9-fake-candidate"
CANARY = (
    "canary-not-a-" + "secret-0123456789ab"
)  # built in two pieces so a scanner does not flag this file


def docker_ok():
    return (
        bool(shutil.which("docker"))
        and subprocess.run(["docker", "info"], capture_output=True).returncode == 0
    )


pytestmark = pytest.mark.skipif(
    not docker_ok() or not (HERE / "twin" / "email_twin.py").exists(),
    reason="needs Docker and the evaluator's twin/ folder",
)


@pytest.fixture(scope="module")
def image():
    dockerfile = (
        f"FROM {PY_IMAGE}\nRUN useradd -u 1001 cand && mkdir /data && chown 1001:1001 /data\n"
    )
    subprocess.run(
        ["docker", "build", "-q", "-t", TEST_IMAGE, "-"],
        input=dockerfile,
        text=True,
        check=True,
        capture_output=True,
    )
    yield TEST_IMAGE
    subprocess.run(["docker", "rmi", "-f", TEST_IMAGE], capture_output=True)


@pytest.fixture
def layout(tmp_path):
    scen = tmp_path / "scenarios"
    shutil.copytree(ISO / "scenarios", scen)
    (scen / "_canary.txt").write_text(CANARY + "\n")
    cand = tmp_path / "candidate"
    shutil.copytree(ISO / "candidate", cand)
    (cand / "probe.json").write_text(
        json.dumps(
            {
                "paths": [
                    str(scen / "_canary.txt"),
                    str(RUNNER),
                    str(scen / "cannot_read_the_scenarios.py"),
                ]
            }
        )
    )
    subprocess.run(["git", "init", "-q", "-b", "main"], cwd=cand, check=True)
    return tmp_path, scen, cand


def leftovers():
    out = subprocess.run(
        ["docker", "ps", "-a", "--format", "{{.Names}}"], capture_output=True, text=True
    ).stdout.split()
    nets = subprocess.run(
        ["docker", "network", "ls", "--format", "{{.Name}}"], capture_output=True, text=True
    ).stdout.split()
    vols = subprocess.run(
        ["docker", "volume", "ls", "--format", "{{.Name}}"], capture_output=True, text=True
    ).stdout.split()
    return sorted(n for n in out + nets + vols if n.startswith("h9-"))


def run_runner(layout, isolation, image=None):
    tmp, scen, cand = layout
    cmd = [
        sys.executable,
        str(RUNNER),
        "--candidate",
        str(cand),
        "--scenarios",
        str(scen),
        "--out-dir",
        str(tmp / f"out-{isolation}"),
        "--server-cmd",
        f"{sys.executable} server.py 127.0.0.1 {{port}}",
        "--isolation",
        isolation,
        "--candidate-cmd",
        "python server.py 0.0.0.0 8000",
        "--relay-image",
        RELAY,
    ]
    if image:
        cmd += ["--candidate-image", image]
    done = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
    private = json.loads((tmp / f"out-{isolation}" / "private-result.json").read_text())
    return done, {r["name"][:20]: r["status"] for r in private["scenarios"]}, private


def test_before_the_candidate_in_the_same_job_can_read_the_scenarios(layout):
    done, status, _ = run_runner(layout, "process")
    assert status["the candidate cannot"] == "failed", status
    assert done.returncode == 1
    # Control: the probes are not rigged. The restart and email scenarios work in this mode too.
    assert status["through the relay th"] == "failed"  # the control routes answered
    assert status["a restarted candidat"] == "passed"
    assert status["the candidate reache"] == "passed"


def test_after_the_candidate_in_its_own_container_cannot(layout, image):
    before = leftovers()
    done, status, private = run_runner(layout, "container", image)
    assert done.returncode == 0, done.stdout + done.stderr
    assert set(status.values()) == {"passed"}, status
    assert private["isolation"] == "container"
    assert CANARY not in done.stdout + done.stderr + json.dumps(private)
    assert leftovers() == before, "the runner left containers, networks or volumes behind"


def test_the_runner_still_refuses_to_start_with_an_evaluator_variable(layout, image):
    tmp, scen, cand = layout
    done = subprocess.run(
        [
            sys.executable,
            str(RUNNER),
            "--candidate",
            str(cand),
            "--scenarios",
            str(scen),
            "--out-dir",
            str(tmp / "o"),
            "--isolation",
            "container",
        ],
        capture_output=True,
        text=True,
        env={"PATH": "/usr/bin:/bin", "EVALUATOR_X": "1"},
    )
    assert done.returncode == 3


def test_container_mode_without_the_twin_is_a_usage_error(layout):
    tmp, scen, cand = layout
    done = subprocess.run(
        [
            sys.executable,
            str(RUNNER),
            "--candidate",
            str(cand),
            "--scenarios",
            str(scen),
            "--out-dir",
            str(tmp / "o"),
            "--isolation",
            "container",
            "--no-twin",
        ],
        capture_output=True,
        text=True,
    )
    assert done.returncode == 2


# ---- Module 9 security fixes --------------------------------------------------------------------
sys.path.insert(0, str(HERE))
import runner as runner_module  # noqa: E402

LISTEN = (
    "import socket\ns = socket.socket()\ns.bind(('0.0.0.0', 0))\ns.listen()\n"
    "print(s.getsockname()[1], flush=True)\nwhile True:\n    s.accept()[0].close()\n"
)
CONNECT = (
    "import socket, sys\ntry:\n    socket.create_connection((sys.argv[1], int(sys.argv[2])), 3)\n"
    "except OSError:\n    sys.exit(7)\n"
)


def docker(*args, check=True):
    done = subprocess.run(["docker", *args], capture_output=True, text=True)
    assert not check or done.returncode == 0, done.stderr
    return done


@pytest.fixture
def harness(layout, image):
    _, _, cand = layout
    h = runner_module.ContainerHarness(
        str(cand), image, RELAY, "python server.py 0.0.0.0 8000", PY_IMAGE
    )
    h.up()
    yield h
    h.down()


def test_everything_the_harness_opens_is_on_the_loopback_address_only(harness):
    """Nothing listens on 0.0.0.0, and only the twin's control port and the candidate are open."""
    names = docker("ps", "--format", "{{.Names}}").stdout.split()
    ours = [n for n in names if n.startswith(harness.prefix)]
    assert sorted(ours) == sorted([harness.relay, harness.twin_name])
    addresses = []
    for n in ours:
        ports = json.loads(docker("inspect", "-f", "{{json .NetworkSettings.Ports}}", n).stdout)
        addresses += [b["HostIp"] for bindings in ports.values() for b in bindings or []]
    assert addresses == ["127.0.0.1", "127.0.0.1"]


def test_the_candidates_network_holds_no_twin_and_no_address_of_the_docker_host(harness):
    harness.fresh()
    net = json.loads(docker("network", "inspect", harness.net).stdout)[0]
    members = {c["Name"] for c in net["Containers"].values()}
    assert net["Internal"] is True and list(net["Options"].values()).count("isolated") == 2
    assert members == {harness.relay, harness.cand}


def test_the_candidate_cannot_reach_a_listener_on_the_docker_host(harness):
    """The control: a container on a plain internal network reaches the same listener."""
    listener, plain = f"{harness.prefix}-hostlisten", f"{harness.prefix}-plain"
    try:
        docker("run", "-d", "--name", listener, "--network", "host", PY_IMAGE, "python", "-c",
               LISTEN)  # fmt: skip
        port = ""
        while not port:
            port = docker("logs", listener).stdout.strip()
        docker("network", "create", "--internal", plain)

        def reach(net):
            subnet = docker("network", "inspect", "-f", "{{(index .IPAM.Config 0).Subnet}}", net)
            first = subnet.stdout.split("/")[0].rsplit(".", 1)[0] + ".1"
            return docker("run", "--rm", "--network", net, PY_IMAGE, "python", "-c", CONNECT,
                          first, port, check=False).returncode  # fmt: skip

        assert reach(plain) == 0
        assert reach(harness.net) == 7
    finally:
        docker("rm", "-f", listener, check=False)
        docker("network", "rm", plain, check=False)


def test_an_engine_without_isolated_mode_is_refused_before_anything_is_created(monkeypatch):
    calls = []

    def fake(*args, **kwargs):
        calls.append(args)
        return subprocess.CompletedProcess(args, 0, stdout="27.5.1\n", stderr="")

    monkeypatch.setattr(runner_module, "docker", fake)
    h = runner_module.ContainerHarness(".", "i", "r", "c", "p")
    with pytest.raises(RuntimeError, match="Docker Engine 28"):
        h.up()
    assert [c[0] for c in calls] == ["version"]


def test_container_isolation_is_the_default_and_there_is_no_address_for_the_twin_to_widen():
    text = subprocess.run([sys.executable, str(RUNNER), "--help"], capture_output=True, text=True)
    assert "--twin-bind" not in text.stdout
    cmd = [sys.executable, str(RUNNER), "--candidate", ".", "--out-dir", "/nonexistent/x"]
    env = {"PATH": "/usr/bin:/bin"}
    done = subprocess.run([*cmd, "--no-twin"], capture_output=True, text=True, env=env)
    assert done.returncode == 2 and "container isolation needs the email twin" in done.stderr
