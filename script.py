import os
import re

folder_path = "/home/korpus-bahasa-Gayo.wiki"

for filename in os.listdir(folder_path):
    if filename.endswith(".md"):
        file_path = os.path.join(folder_path, filename)
        
        with open(file_path, "r", encoding="utf-8") as f:
            lines = f.readlines()
        
        # Hapus YAML metadata di awal file
        new_lines = []
        in_yaml_block = False
        for line in lines:
            if line.strip() == "---":
                in_yaml_block = not in_yaml_block
                continue
            if not in_yaml_block:
                new_lines.append(line)
        
        # Simpan kembali file tanpa YAML metadata
        with open(file_path, "w", encoding="utf-8") as f:
            f.writelines(new_lines)

print("YAML metadata telah dihapus dari semua file Markdown.")
