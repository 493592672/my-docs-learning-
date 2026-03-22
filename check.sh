#!/bin/bash
echo "🔍 Step 1: 正在提取术语并生成词汇表..."
docker run --rm -v "$(pwd):/app" -w /app python:3.11-slim python extract_terms.py

echo -e "\n👮 Step 2: 正在进行风格审查 (Vale)..."
docker run --rm -v "$(pwd):/app" -w /app jdkato/vale website/docs

echo -e "\n✨ 检查完成！如果上方没有红色 Error，你可以安心提交文档了。"
