import os

LINE = "Shh—nine more minutes. I'll skip breakfast, invent traffic, and tomorrow-me can be mad at both of us."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
