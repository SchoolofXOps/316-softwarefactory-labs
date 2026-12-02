#!/usr/bin/env python3
"""twin_server.py: the email twin, as it runs in its own container for container isolation.

Two ports, because two different parties use the twin:

  8025  the whole twin, with its control routes (`/_twin/...`). Docker publishes this port on the
        runner's loopback address only, and the runner uses it to set faults and read what was sent.
  9000  `POST /v1/messages` and nothing else. The relay forwards the candidate to this port, so a
        candidate can send a message but cannot read or clear faults, or erase what was recorded.

This container is not on the candidate's network. Standard library only.
"""

import http.client
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from twin.email_twin import EmailTwin

CONTROL_PORT, SEND_PORT = 8025, 9000
MAX_BODY = 64 * 1024
REQUEST_HEADERS = ("Content-Type", "Idempotency-Key")
REPLY_HEADERS = ("Content-Type", "Retry-After", "Idempotent-Replayed")


class SendOnly(BaseHTTPRequestHandler):
    """Any other method gets the standard library's 501."""

    def log_message(self, *args):
        pass

    def answer(self, status, headers=(), data=b""):
        self.send_response(status)
        for name, value in headers:
            self.send_header(name, value)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_POST(self):
        length = self.headers.get("Content-Length") or "0"
        if self.path != "/v1/messages":
            return self.answer(404)
        if not length.isdecimal() or int(length) > MAX_BODY:
            return self.answer(413)
        # A new request is built from these parts only. Nothing else from the candidate is passed on.
        body = self.rfile.read(int(length))
        headers = {n: self.headers[n] for n in REQUEST_HEADERS if self.headers.get(n)}
        twin = http.client.HTTPConnection("127.0.0.1", CONTROL_PORT)
        try:
            twin.request("POST", "/v1/messages", body, headers)
            reply = twin.getresponse()
            kept = [(n, reply.headers[n]) for n in REPLY_HEADERS if reply.headers.get(n)]
            self.answer(reply.status, kept, reply.read())
        except (BrokenPipeError, ConnectionResetError):
            pass  # the candidate gave up waiting; the twin has still handled the message
        finally:
            twin.close()


if __name__ == "__main__":
    EmailTwin(host="0.0.0.0", port=CONTROL_PORT).start()  # the container's own addresses
    ThreadingHTTPServer(("0.0.0.0", SEND_PORT), SendOnly).serve_forever()
