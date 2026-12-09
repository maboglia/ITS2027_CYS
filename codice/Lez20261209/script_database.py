import sqlite3


conn = sqlite3.connect("games.db")  # crea il file se non esiste
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS games (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    game TEXT NOT NULL,
    genre TEXT NOT NULL,
    publisher TEXT NOT NULL,
    original_platform TEXT NOT NULL,
    year INTEGER
)
""")

conn.commit()
conn.close()