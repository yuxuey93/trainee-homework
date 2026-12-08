# 第 1 周 · 命令行与 Git

截止：2026-12-09 23:59（北京时间）

## 要交什么

一个 shell 脚本：统计某个文件夹里有多少个 `.txt` 文件。

- 脚本文件放在这里，比如 `count_txt.sh`
- 在下面写清楚怎么运行、运行结果是什么

## 我的说明

我编写了 `count_txt.sh` Shell 脚本，用于统计指定文件夹中 `.txt` 文件的数量。

### 1. 运行方法

在 Git Bash 中进入作业仓库根目录，执行：

```bash
bash ./week01/count_txt.sh ./week01
```

### 2. 测试结果

- 测试 week01 文件夹：当前没有 `.txt` 文件，程序输出数量为 0。
- 创建临时测试文件夹，并放入 3 个 `.txt` 文件，程序成功统计出 3 个。

测试命令：

```bash
bash ./week01/count_txt.sh /tmp/count_txt_test
```

运行结果：

```text
Folder: /tmp/count_txt_test
Number of .txt files: 3
```

### 3. 遇到的问题

在读取 README 文件时遇到了中文编码显示乱码的问题，通过指定 UTF-8 编码解决。在运行 Shell 脚本时，熟悉了 Git Bash 的基本操作和命令输入方式。

通过本次练习，我初步掌握了 Shell 脚本的编写、运行和测试方法。
