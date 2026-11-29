"""Tiny notes API: POST text to create a note, GET /<id> to read it."""
import json
import secrets
from http.server import BaseHTTPRequestHandler, HTTPServer

NOTES = {}
MAX_BYTES = 10_000  # one screen of text


class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        size = int(self.headers.get("Content-Length") or 0)
        if size > MAX_BYTES:
            self.send_error(413, f"notes are limited to {MAX_BYTES} bytes")
            return
        text = self.rfile.read(size).decode()
        note_id = secrets.token_urlsafe(8)  # sequential ids let anyone enumerate every note
        NOTES[note_id] = text
        self.send_response(201)
        self.end_headers()
        self.wfile.write(note_id.encode())

    def do_GET(self):
        note = NOTES.get(self.path.lstrip("/"))
        if note is None:
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps({"text": note}).encode())


    def do_DELETE(self):
        if NOTES.pop(self.path.lstrip("/"), None) is None:
            self.send_error(404)
            return
        self.send_response(204)
        self.end_headers()


if __name__ == "__main__":
    HTTPServer(("", 8001), Handler).serve_forever()
