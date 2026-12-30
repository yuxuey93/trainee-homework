import json
import sqlite3
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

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


def add_todo(title):
    conn = sqlite3.connect(DB_FILE)
    cur = conn.execute("INSERT INTO todos (title) VALUES (?)", (title,))
    new_id = cur.lastrowid
    conn.commit()
    conn.close()
    return {"id": new_id, "title": title, "done": False}


def search_todos(keyword):
    conn = sqlite3.connect(DB_FILE)
    rows = conn.execute("SELECT id, title, done FROM todos WHERE title LIKE ?", ("%" + keyword + "%",)).fetchall()
    conn.close()
    result = []
    for row in rows:
        result.append({"id": row[0], "title": row[1], "done": bool(row[2])})
    return result


class Handler(BaseHTTPRequestHandler):
    def send_json(self, code, data):
        text = json.dumps(data, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(text)))
        self.end_headers()
        self.wfile.write(text)

    def do_GET(self):
        if urlparse(self.path).path in ("/", "/index.html"):
            html = open("index.html", "rb").read()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(html)))
            self.end_headers()
            self.wfile.write(html)
            return
        if urlparse(self.path).path != "/todos":
            self.send_json(404, {"error": "not found"})
            return
        params = parse_qs(urlparse(self.path).query)
        q = params.get("q", [""])[0]
        if q:
            todos = search_todos(q)
            if not todos:
                self.send_json(404, {"error": "not found"})
                return
        else:
            todos = read_todos()
        self.send_json(200, todos)

    def do_POST(self):
        if urlparse(self.path).path != "/todos":
            self.send_json(404, {"error": "not found"})
            return
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length)
        try:
            data = json.loads(body)
        except (json.JSONDecodeError, UnicodeDecodeError):
            self.send_json(400, {"error": "invalid json"})
            return
        if not isinstance(data, dict) or not data.get("title"):
            self.send_json(400, {"error": "title is required"})
            return
        todo = add_todo(data["title"])
        self.send_json(201, todo)


start_db()
server = ThreadingHTTPServer(("0.0.0.0", PORT), Handler)
print("服务已启动：http://localhost:8000")
server.serve_forever()
