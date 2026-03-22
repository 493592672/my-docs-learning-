import re
import os

docs_path = './website/docs'
# 排除掉生成的词汇表本身，避免死循环扫描
output_file = 'glossary.md'
output_path = os.path.join(docs_path, output_file)

table_pattern = re.compile(r'\|\s*([\u4e00-\u9fa5A-Z\s/]+)\s*\|\s*([a-zA-Z\s\'/-]+)\s*\|')
bracket_pattern = re.compile(r'([\u4e00-\u9fa5]+)\s*[(\uFF08]([a-zA-Z\s\']+)[)\uFF09]')

found_terms = []

if os.path.exists(docs_path):
    for root, dirs, files in os.walk(docs_path):
        for file in files:
            # 跳过我们即将生成的词汇表文件
            if file == output_file: continue
            if file.endswith(('.md', '.mdx')):
                with open(os.path.join(root, file), 'r', encoding='utf-8') as f:
                    for line in f:
                        if '---|---' in line: continue
                        t_matches = table_pattern.findall(line)
                        if t_matches:
                            t_matches = [(cn, en) for cn, en in t_matches if "中文名" not in cn]
                            found_terms.extend(t_matches)
                        b_matches = bracket_pattern.findall(line)
                        if b_matches:
                            found_terms.extend(b_matches)

if found_terms:
    unique_terms = sorted(list(set((cn.strip(), en.strip()) for cn, en in found_terms)))
    
    # --- 新增：生成 Markdown 页面逻辑 ---
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("# 📖 术语词汇表 (Glossary)\n\n")
        f.write("此页面由自动化脚本从项目文档中实时提取生成。\n\n")
        f.write("| 中文名称 | 英文对应 (English) |\n")
        f.write("| :--- | :--- |\n")
        for cn, en in unique_terms:
            f.write(f"| {cn} | {en} |\n")
    
    print(f"✅ 成功提取 {len(unique_terms)} 个术语并已更新至: {output_path}")
else:
    print("❌ 未发现术语，未生成文件。")
