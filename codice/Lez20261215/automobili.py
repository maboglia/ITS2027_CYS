"""client per la tabella automobili"""

import sqlite3
import json


conn = sqlite3.connect('corso_cys.db')

conn.row_factory = sqlite3.Row # restituisce righe accessibili attraverso il NOME della colonna, non solo attraverso l'indice numerico

cursor = conn.cursor()

cursor.execute('SELECT * FROM automobili')



rows = cursor.fetchall()

# colonne = ['id', 'marca', 'modello', 'clindrata', 'posti', 'prezzo']

# lista_automobili = [dict(zip(colonne, row)) for row in rows] # list comprehension
lista_automobili = [dict(row) for row in rows] # list comprehension

# for row in rows:
#     lista_automobili.append(dict(zip(colonne, row)))





automobili_json = json.dumps([dict(row) for row in rows], indent=4)

print(automobili_json)





conn.close()




