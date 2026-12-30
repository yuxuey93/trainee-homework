# 第 4 周 · 阶段一结业项目

截止：2026-12-29 23:59（北京时间）

## 要交什么

待办清单服务，要求见[课程页](https://minrit.github.io/trainee-2027/)「阶段一验收」：

- 用 Python 写，数据存 SQLite
- `GET /todos`、`POST /todos`、`GET /todos?q=关键词`
- 这个文件夹里的 README 要写清楚从零开始怎么跑起来，并附 curl 调用示例
- 至少 5 次能看懂在改什么的提交

## 我的说明

### 做了什么

一个单文件的待办清单服务 `todo_service.py`，只用 Python 自带的 `http.server`、`sqlite3`、`json` 三个库，不用装任何第三方包。

- 数据存在同目录的 `todos.db` 里，表 `todos` 就三列：`id`（自增主键）、`title`（待办内容，不能为空）、`done`（0 表示没做完，1 表示做完了）。
- `GET /todos` 把全部待办以 JSON 数组返回；带 `?q=关键词` 时只返回标题里含这个关键词的（用 SQL 的 `LIKE` 做模糊匹配），一条都没搜到就返回 404。
- `POST /todos` 收一个 JSON，形如 `{"title": "背单词"}`，新增一条后返回 201 和这条新记录（带上了数据库分配的 `id`）。
- 出错的时候：请求体不是合法 JSON、或者没有 `title` 字段，返回 400；`?q=` 搜不到返回 404；路径不是 `/todos`，返回 404。响应体都是 `{"error": "..."}` 这种 JSON。
- 数据库文件 `todos.db` 已被 `.gitignore`（`*.db`）忽略（仓库根目录和 `week04/` 下各有一份），不会推到 GitHub 上。第一次运行时会自动建库建表，不用手动准备。

### 怎么运行

需要 Python 3（`sqlite3`、`http.server`、`json` 都是自带的，不用 `pip install` 任何东西），Linux / macOS / WSL 都能跑。

```bash
cd trainee-homework/week04     # 进入本文件夹
python3 todo_service.py
```

看到 `服务已启动：http://localhost:8000` 就是起来了。这个终端窗口会一直占着（它要一直听着 8000 端口），要调接口就再开一个终端。想停掉按 `Ctrl + C`。

第一次跑的时候目录里还没有 `todos.db`，服务会自己建一个空库，所以这时候 `curl http://localhost:8000/todos` 返回的是 `[]`。先用下面的 `POST` 加两条，再查就有东西了。

起来以后在浏览器里打开 <http://localhost:8000/todos> 也能看，就是直接返回那段 JSON。

### 网页界面

服务起来以后，在浏览器里打开 <http://localhost:8000/>，就是这个服务的网页版：输入一条待办点「添加」、在搜索框里输关键词点「搜索」，列表会跟着变。页面是 `index.html`，它用 `fetch` 调的就是上面那两个接口（`GET /todos`、`POST /todos`）。

### curl 调用示例

下面这些都在**另一个**终端里跑（服务那个窗口别关）。

查全部待办：

```bash
curl http://localhost:8000/todos
```

返回（这里是已经 `POST` 过两条之后的输出，空库时是 `[]`）：

```json
[{"id": 1, "title": "背单词", "done": false}, {"id": 2, "title": "写作业", "done": false}]
```

新增一条：

```bash
curl -X POST http://localhost:8000/todos -H "Content-Type: application/json" -d '{"title": "买菜"}'
```

返回 201：

```json
{"id": 3, "title": "买菜", "done": false}
```

按关键词搜（搜「作业」）：

```bash
curl -G --data-urlencode "q=作业" http://localhost:8000/todos
```

`-G` 表示把 `--data-urlencode` 里的内容当成查询参数拼到网址后面，并自动做 URL 编码。直接写 `curl "http://localhost:8000/todos?q=作业"` 在 Windows 终端里中文会按 GBK 发出去，服务端解不出来，会返回 `[]`。

返回：

```json
[{"id": 2, "title": "写作业", "done": false}]
```

看看错误的时候返回什么：

```bash
curl -i http://localhost:8000/nope                    # 404 {"error": "not found"}
curl -i "http://localhost:8000/todos?q=zzz"           # 404 {"error": "not found"}（搜不到）
curl -i -X POST http://localhost:8000/todos -d 'oops'  # 400 {"error": "invalid json"}
curl -i -X POST http://localhost:8000/todos -d '{}'    # 400 {"error": "title is required"}
```

验证数据是不是真的存下来了：`Ctrl + C` 停掉服务，再 `python3 todo_service.py` 重新起，然后 `curl http://localhost:8000/todos`，刚才加的「买菜」还在，说明数据确实写进了 `todos.db`，不是只存在内存里。

### 提交记录

每次只改一件事，`git log` 里能看到全部：

1. `Add week04 todo service skeleton` —— 17 行的最小骨架：起服务，`GET /todos` 固定返回 `[]`。
2. `Store todos in SQLite and read them in GET /todos` —— 加上建表、读库，`GET` 改成从数据库里读。
3. `Add POST /todos to create a todo and return Chinese text directly` —— 加 `POST` 新增，并让返回的中文不被转义成 `\uXXXX`。
4. `Add q keyword filter to GET /todos` —— 加 `?q=` 关键词过滤。
5. `Return 400 for bad requests and 404 for unknown paths` —— 加 400 / 404 这些出错的分支。
6. `Return 400 when the request body is not valid UTF-8` —— 请求体不是合法 UTF-8 时也回 400，而不是让服务报错断开。
7. `Return 404 when q finds nothing` —— `?q=` 一条都没搜到的时候返回 404，而不是 200 加空列表。

### 遇到的问题

- **nano 里按 `Ctrl + X` 没反应**：后来改成用 `sed -i 's/旧/新/' 文件名` 直接改文件。`sed` 的 `s` 是替换，`-i` 是直接改原文件。
- **`NameError: name 'todos' is not defined`**：在 `>>>` 里练的时候重开了一次 `python3`，之前赋值的变量就没了。Python 的交互模式退出后变量不保留，要用得重新赋值一遍。
- **`json.dumps` 出来的中文变成 `\u80cc\u5355\u8bcd`**：`json.dumps` 默认把非 ASCII 字符转义成 `\uXXXX`，加上 `ensure_ascii=False` 才会原样输出中文。`\u80cc\u5355\u8bcd` 其实就是「背单词」。
- **`RecursionError: maximum recursion depth exceeded`**：练 `def` 的时候在函数体里又写了 `say()`，函数一调用就调自己，无限循环了，把函数体里那行 `say()` 删掉就好。
- **`Content-Length` 为什么要自己算**：`http.server` 不会自动帮你带这个头，得自己 `send_header("Content-Length", str(len(text)))`，长度要用 `encode()` 之后的字节数，不是字符数。
- **POST 里 `json.loads(body)` 的异常**：一开始只抓了 `JSONDecodeError`，但 curl 在 Windows 终端里发中文时，字节可能不是 UTF-8，`json.loads` 会抛 `UnicodeDecodeError`，服务直接报错、curl 那边什么响应都收不到。把它一起抓了回 400 就稳了。
- **SQL 里为什么用 `?` 占位**：`"SELECT ... WHERE title LIKE ?"` 后面跟 `("%" + keyword + "%",)`，让 `sqlite3` 自己去拼字符串，不要用 `%` 或 `+` 把关键词直接拼进 SQL 里，避免 SQL 注入。
- **`done` 存的是 0/1，返回的是 `false/true`**：SQLite 没有专门的布尔类型，所以用 0/1 存，读出来时用 `bool(row[2])` 转一下，JSON 里才是 `false`。
