import os

LINE = "Dad said never trust a man who knocks, so I ignored the firefighter — I now own a very open-plan kitchen."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
