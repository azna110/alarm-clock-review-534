import os

TEXT = (
    "★★★★★ It screams at 6:30 like I owe it money, but its thumb-polished "
    "snooze button lets me pay the debt nine minutes at a time."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")
