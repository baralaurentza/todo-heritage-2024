import os

# One line: the 2024 TODO has aged into a protected monument.
LINE = "// TODO since 2024 isn't procrastination anymore; at this point it's heritage architecture, and touching it needs a permit."

# Revision: permit office closed since 2024.
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
