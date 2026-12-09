import csv
import sqlite3



with sqlite3.connect("games.db") as conn:
    cursor = conn.cursor()

    with open("games.csv", "r", encoding="utf-8") as file:
        reader = csv.reader(file)
        next(reader)  # Salta l'intestazione del file CSV
        
        generi_univoci = set()  # Insieme per memorizzare i generi univoci
        
        for riga in reader:
            game, genre, publisher, original_platform, year = riga
            generi_univoci.add(genre)

        cursor.execute("""
                       CREATE TABLE IF NOT EXISTS genres (
                           id INTEGER PRIMARY KEY AUTOINCREMENT,
                           genre TEXT NOT NULL UNIQUE
                       )""")


        # Stampa i generi univoci
        print("Generi univoci:")
        for genere in generi_univoci:
            print(genere)
            cursor.execute("INSERT INTO genres (genre) VALUES (?)", (genere,))
        
        conn.commit()  # Salva le modifiche al database

print("Tutto ok: generi univoci inseriti nel database.")
