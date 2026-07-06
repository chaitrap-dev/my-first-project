from datetime import datetime
from pathlib import Path

# File to update
file_path = Path("daily_log.md")

timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

entry = f"- Updated on {timestamp}\n"

if file_path.exists():
    with open(file_path, "a", encoding="utf-8") as f:
        f.write(entry)
else:
    with open(file_path, "w", encoding="utf-8") as f:
        f.write("# Daily Development Log\n\n")
        f.write(entry)

print("Daily log updated.")
