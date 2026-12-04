import os

# Entry for make.fun: Sorry About the API Bill.
# Writes exactly one line — the entry — to /output/entry.txt.
LINE = "Sorry about the API bill — I asked myself one question at 2 a.m. and we argued about it 40,000 times."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
