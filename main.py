import os
LINE = "Sorry I'm late — at 6:30 Monday stopped me at the border of my blanket, still in pajamas, and confiscated my alarm as contraband."
assert len(LINE) <= 160 and "\n" not in LINE
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
