# 第 3 周 · 网络、HTTP、JSON、SQL

截止：2026-12-23 23:59（北京时间）

## 要交什么

三张截图放在这里：

1. `curl -v` 请求一个网站的输出
2. 浏览器开发者工具「网络」面板里的一个请求（能看到请求头和状态码）
3. SQL 之母的练习过程截图（闯关进度不展示，交学习/挑战过程截图）

## 我的说明

### 1. curl 请求网站
在 WSL 的 Ubuntu 终端里运行：

```bash
curl -v https://example.com
```

输出里能看到请求行（`GET / HTTP/2`、`Host: example.com` 等请求头），以及响应状态 `< HTTP/2 200` 和 `content-type`、`server` 等响应头，截图见 `1-curl.png`。

### 2. 浏览器「网络」面板
Chrome 打开 https://example.com ，F12 打开开发者工具 → Network（网络）→ 刷新页面 → 点选 `example.com` 请求，Headers 里可以看到 Request URL、Request Method GET、Status Code 200 OK 和 Response headers，截图见 `2-network.png`。

### 3. SQL 之母练习
在 https://sqlmother.yupi.icu/ 跟着教程练习 SQL：基础语法的查询、条件、排序、函数、分组聚合，进阶做到关联查询（cross join / inner join / outer join）。`3-sqlmother-1.png` 是做到 outer join 这一关时的练习截图（SQL 语句与执行结果）。

另外附上三张手写的 SQL 语法笔记照片（`3-sqlmother-2.png`、`3-sqlmother-3.png`、`3-sqlmother-4.png`），记了查询、条件、`IS NULL`、通配符 `%`/`_`、`AND`/`OR`/`NOT`、`DISTINCT`、`ORDER BY`、`LIMIT`，以及分组聚合（`GROUP BY` / `HAVING`）和关联查询（`cross join` / `inner join` / `outer join`）的写法和例子。

遇到的问题：记过几次 `no such column` 和 `near "when": syntax error`，原因是列名取错表、`where` 误写成 `when`、多写逗号；`join` 的列名要按两张表各自的字段名配对（如 `student.class_id = class.id`）。
