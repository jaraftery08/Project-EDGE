import pandas as pd
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"

print("=" * 50)
print("🏈 PROJECT EDGE")
print("=" * 50)

print(f"\nProject Folder: {BASE_DIR}")
print(f"Raw Data Folder: {RAW_DIR}")

# Count CSV files
csv_files = list(RAW_DIR.glob("*.csv"))

print(f"\nFound {len(csv_files)} CSV file(s).")

if len(csv_files) == 0:
    print("\nNo data yet. Ready to import NFL history!")
else:
    print("\nFiles:")
for file in csv_files:
    print("-", file.name)