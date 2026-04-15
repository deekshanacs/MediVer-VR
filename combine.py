import os

with open("index.html", "w", encoding="utf-8") as out:
    for i in range(1, 5):
        with open(f"part{i}.html", "r", encoding="utf-8") as f:
            out.write(f.read())
            out.write("\n")
