"""Tiny notes API: POST text to create a note, GET /<id> to read it."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

NOTES = {}


class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        text = self.rfile.read(int(self.headers["Content-Length"])).decode()
        note_id = str(len(NOTES) + 1)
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


if __name__ == "__main__":
    HTTPServer(("", 8001), Handler).serve_forever()
