import json
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = 8000


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps([]).encode())


server = HTTPServer(("0.0.0.0", PORT), Handler)
print("服务已启动：http://localhost:8000")
server.serve_forever()
