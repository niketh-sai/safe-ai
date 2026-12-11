"""Vercel serverless HTTP endpoint for the policy answer checker."""

import json
from dataclasses import asdict
from http.server import BaseHTTPRequestHandler

from checker import check_answer


class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        try:
            length = int(self.headers.get("Content-Length", "0"))
            payload = json.loads(self.rfile.read(length))
            reference = payload.get("reference")
            answer = payload.get("answer")
            if not isinstance(reference, str) or not isinstance(answer, str):
                self._send_json(400, {"error": "reference and answer must both be strings"})
                return
            claims = [asdict(result) for result in check_answer(reference, answer)]
            self._send_json(200, {"claims": claims})
        except (json.JSONDecodeError, UnicodeDecodeError, ValueError):
            self._send_json(400, {"error": "Request body must be valid JSON"})

    def do_GET(self):
        self._send_json(200, {"ok": True, "message": "POST reference and answer to this endpoint."})

    def _send_json(self, status, data):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)
