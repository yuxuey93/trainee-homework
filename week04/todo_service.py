import json
import sqlite3
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = 8000
DB_FILE = "todos.db"


def start_db():
    conn = sqlite3.connect(DB_FILE)
    conn.execute("CREATE TABLE IF NOT EXISTS todos (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, done INTEGER DEFAULT 0)")
    conn.commit()
    conn.close()


def read_todos():
    conn = sqlite3.connect(DB_FILE)
    rows = conn.execute("SELECT id, title, done FROM todos").fetchall()
    conn.close()
    result = []
    for row in rows:
        result.append({"id": row[0], "title": row[1], "done": bool(row[2])})
    return result


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(read_todos()).encode())


start_db()
server = HTTPServer(("0.0.0.0", PORT), Handler)
print("服务已启动：http://localhost:8000")
server.serve_forever()
