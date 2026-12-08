#!/usr/bin/env bash

# 获取要统计的文件夹，默认统计当前文件夹
target_dir="${1:-.}"

# 检查文件夹是否存在
if [[ ! -d "$target_dir" ]]; then
    echo "Error: folder does not exist: $target_dir"
    exit 1
fi

# 初始化计数器
count=0

# 统计文件夹中的 txt 文件
for file in "$target_dir"/*.txt; do
    if [[ -f "$file" ]]; then
        count=$((count + 1))
    fi
done

# 输出统计结果
echo "Folder: $target_dir"
echo "Number of .txt files: $count"