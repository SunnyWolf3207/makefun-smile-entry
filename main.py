import os

SENTENCE = "You look like someone who still waves at dogs, and honestly, the world needs more of that."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(SENTENCE)

print("Wrote /output/entry.txt")
