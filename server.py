#!/usr/bin/env python3
import http.server
import socketserver
import os
import socket

PORT = 18903
DIR = os.path.dirname(os.path.abspath(__file__))

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIR, **kwargs)
    def log_message(self, format, *args):
        pass

socketserver.TCPServer.allow_reuse_address = True
with socketserver.TCPServer(("0.0.0.0", PORT), Handler) as httpd:
    print(f"🐾 宠物进化田园 运行在 http://0.0.0.0:{PORT}", flush=True)
    httpd.serve_forever()
