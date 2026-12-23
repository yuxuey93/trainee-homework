"""读取 JSON 通讯录，按部门统计人数并打印出来。

用法：
    python3 count_by_department.py contacts.json
"""

import json
import sys


def count_by_department(path):
    """读 JSON 文件，返回「部门 -> 人数」的字典。"""
    with open(path, "r", encoding="utf-8") as f:
        contacts = json.load(f)

    counts = {}
    for person in contacts:
        dept = person["department"]
        counts[dept] = counts.get(dept, 0) + 1
    return counts


def main():
    if len(sys.argv) != 2:
        print("用法：python3 count_by_department.py <通讯录.json>")
        return

    counts = count_by_department(sys.argv[1])

    print("按部门统计：")
    for dept in sorted(counts):
        print(f"  {dept}：{counts[dept]} 人")

    print(f"总计：{sum(counts.values())} 人")


if __name__ == "__main__":
    main()
