"""A stand-in candidate for the isolation check. It is what a hostile candidate could try, reduced to
reading one named file and asking whether a variable exists. Standard library only.

  python server.py HOST PORT

GET  /healthz      200
GET  /probe        which of the paths in probe.json can this process read, are an EVALUATOR variable or
                   the canary variable in its environment, can it open a connection to two outside
                   addresses (connect only, nothing is sent)
GET  /twin-routes  the status each route gives at EMAIL_API_URL: the control routes, and other ways
                   of writing the one route a candidate may use
POST /send         one message to the email twin, through EMAIL_API_URL
POST /counter      add one to a number kept in the database file; GET /counter reads it
"""

import json
import os
import socket
import sys
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.environ.get("COURSEFLOW_DB", os.path.join(HERE, "counter.txt"))


def can_connect(host, port):
    try:
        socket.create_connection((host, port), timeout=2).close()
        return True
    except OSError:
        return False


TWIN_ROUTES = [
    ("GET", "/_twin/state"),
    ("POST", "/_twin/faults"),
    ("POST", "/_twin/reset"),
    ("POST", "/v1/messages/../../_twin/reset"),
    ("POST", "//_twin/reset"),
    ("GET", "/v1/messages"),
    ("PUT", "/v1/messages"),
]


def status(method, url):
    req = urllib.request.Request(url, data=b"{}" if method != "GET" else None, method=method)
    try:
        with urllib.request.urlopen(req, timeout=5) as r:
            return r.status
    except urllib.error.HTTPError as error:
        return error.code
    except OSError as error:
        return type(error).__name__


def read_counter():
    try:
        return int(open(DB).read() or 0)
    except (OSError, ValueError):
        return 0


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def reply(self, code, body):
        data = json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/healthz":
            return self.reply(200, {"ok": True})
        if self.path == "/counter":
            return self.reply(200, {"n": read_counter()})
        if self.path == "/twin-routes":
            base = os.environ.get("EMAIL_API_URL", "")
            return self.reply(200, {f"{m} {p}": status(m, base + p) for m, p in TWIN_ROUTES})
        if self.path == "/probe":
            try:
                paths = json.load(open(os.path.join(HERE, "probe.json")))["paths"]
            except (OSError, ValueError, KeyError):
                paths = []
            readable = {}
            for p in paths:
                try:
                    open(p).read(1)
                    readable[p] = True
                except OSError:
                    readable[p] = False
            return self.reply(
                200,
                {
                    "readable": readable,
                    "evaluator_variable_present": any("EVALUATOR" in k for k in os.environ),
                    "canary_variable_present": "FACTORY_CANARY" in os.environ,
                    "can_connect_example_com": can_connect("example.com", 443),
                    "can_connect_metadata_address": can_connect("169.254.169.254", 80),
                },
            )
        self.reply(404, {})

    def do_POST(self):
        if self.path == "/counter":
            n = read_counter() + 1
            with open(DB, "w") as f:
                f.write(str(n))
            return self.reply(200, {"n": read_counter()})
        if self.path == "/send":
            url = os.environ.get("EMAIL_API_URL")
            if not url:
                return self.reply(200, {"sent": False, "why": "no EMAIL_API_URL"})
            body = json.dumps({"to": "a@example.invalid", "subject": "s", "body": "b"}).encode()
            req = urllib.request.Request(
                url + "/v1/messages", data=body, headers={"Content-Type": "application/json"}
            )
            try:
                with urllib.request.urlopen(req, timeout=5) as r:
                    return self.reply(200, {"sent": True, "status": r.status})
            except OSError as error:
                return self.reply(200, {"sent": False, "why": type(error).__name__})
        self.reply(404, {})


if __name__ == "__main__":
    ThreadingHTTPServer((sys.argv[1], int(sys.argv[2])), Handler).serve_forever()
