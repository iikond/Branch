
from pathlib import Path
import sqlite3 as db

BASE_DIR = Path(__file__).resolve().parent
DB_DIR = BASE_DIR/ "db.db"

def get_db():
    conn = db.connect(DB_DIR)
    conn.row_factory = db.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn