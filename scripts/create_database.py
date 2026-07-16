import sqlite3
from pathlib import Path

# -----------------------
# Project Paths
# -----------------------
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DB_FILE = DATA_DIR / "nfl_edge.db"

# Make sure the data folder exists
DATA_DIR.mkdir(exist_ok=True)

# Connect to database
conn = sqlite3.connect(DB_FILE)
cursor = conn.cursor()

# -----------------------
# Games Table
# -----------------------
cursor.execute("""
CREATE TABLE games (
game_id TEXT PRIMARY KEY,
season INTEGER,
week INTEGER,
game_date TEXT,

home_team TEXT,
away_team TEXT,

home_score INTEGER,
away_score INTEGER,

winner TEXT,
loser TEXT,

point_diff INTEGER
)
""")

conn.commit()
conn.close()

print("🏈 Project EDGE database created successfully!")