import os

entry = """Yesterday I closed the root-cause investigation on the outage; today I'm doing a final review of the one-character fix before we ship it."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(entry)
print(entry)
