import os

LINE = "Shh—nine more minutes. I'll skip breakfast, invent traffic, and tomorrow-me can be mad at both of us."

OUTPUT = "/output/entry.txt"

os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
with open(OUTPUT, "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
