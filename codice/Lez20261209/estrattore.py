import csv, sqlite3

conn = sqlite3.connect("games.db")
cursor = conn.cursor()

with open("games.csv", "r", encoding="utf-8") as file:
    reader = csv.reader(file)
    

    next(reader)  # Salta l'intestazione del file CSV
    for row in reader:
        game, genre, publisher, original_platform, year = row
        
        year = int(year.replace(" ", "")) # if year else None  # Gestisce il caso in cui l'anno sia vuoto
        
        cursor.execute("""
        INSERT INTO games (game, genre, publisher, original_platform, year)
        VALUES (?, ?, ?, ?, ?)
        """, (game, genre, publisher, original_platform, year))
        
conn.commit()
conn.close()