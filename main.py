import os

LINE = "Day three update: the five-minute task is now load-bearing, has its own roadmap, and just asked me for a status update."

print(LINE)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(LINE)
