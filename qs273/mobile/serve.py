#!/usr/bin/env python3
"""Tiny static server for index.html. No dependencies, no network."""

import http.server
import socketserver
import sys

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8080


class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


if __name__ == "__main__":
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print("serving on http://localhost:%d  (ctrl-c to stop)" % PORT)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass
