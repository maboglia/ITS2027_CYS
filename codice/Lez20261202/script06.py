# Lettura di un file CSV contenente dati sui prodotti.
# Il file viene aperto in modalità "r" (lettura) usando la codifica UTF-8.
file = open("prodotti.csv", "r", encoding="utf-8")

# Crea una lista vuota che conterrà i prodotti letti dal file.
prodotti = list()


# Il ciclo attraversa il file una riga alla volta.
for riga in file:
    # strip() rimuove gli spazi e i caratteri di fine riga ai bordi.
    # split(",") divide la riga in campi usando la virgola come separatore.
    pezzi = riga.strip().split(",")
    # Le due righe commentate mostrano alternative utili durante l'esplorazione:
    # riga = riga.replace("\n", "")
    # print(f"Nome prodotto: {pezzi[0]}, Prezzo: {pezzi[1]}")
    # Aggiunge alla lista una tupla con nome e prezzo del prodotto.
    prodotti.append((pezzi[0], pezzi[1]))


# Scorre la lista prodotti e stampa i campi di ciascuna tupla.
for prodotto in prodotti:
    print(f"Nome prodotto: {prodotto[0]}, Prezzo: {prodotto[1]}")

# Visualizza l'intera lista per osservarne la struttura.
print(prodotti)

# Chiude il file dopo aver terminato la lettura.
file.close()
