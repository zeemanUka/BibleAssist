from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Our KJV SQLite is at the project root
DB_PATH = BASE_DIR / "kjv.sqlite"
