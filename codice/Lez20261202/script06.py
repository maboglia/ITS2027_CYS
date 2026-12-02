# Lavorare con i file csv

file = open("prodotti.csv", "r", encoding="utf-8")

prodotti = list()


for riga in file:
    pezzi = riga.strip().split(",")
    # riga = riga.replace("\n", "")
    # print(f"Nome prodotto: {pezzi[0]}, Prezzo: {pezzi[1]}")
    prodotti.append((pezzi[0], pezzi[1]))
    
    
for prodotto in prodotti:
    print(f"Nome prodotto: {prodotto[0]}, Prezzo: {prodotto[1]}")

print(prodotti)

file.close()
