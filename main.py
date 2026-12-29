import os

LINE = "Phoebe Bridgers, 'Motion Sickness' — 'I hate you for what you did, and I miss you like a little kid' — I looped that line on the bus every morning all winter because it said the exact thing I couldn't."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
