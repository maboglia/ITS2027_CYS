# Lettura del file CSV contenente i dati dei Pokémon.
# Il file viene aperto in modalità lettura con codifica UTF-8.
file_pokemon = open("pokemon.csv", "r", encoding="utf-8")

# Crea una lista vuota destinata a contenere i nomi dei Pokémon.
nomi_pokemon = list()

# Legge il file una riga alla volta.
for riga in file_pokemon:
    # Elimina gli spazi e il fine riga, poi separa i campi in corrispondenza delle virgole.
    pezzi = riga.strip().split(",")
    # Aggiunge alla lista il secondo campo della riga (indice 1).
    nomi_pokemon.append(pezzi[1])


# Apre/crea il file di testo in modalità "w" (scrittura).
# Se il file esiste già, il contenuto precedente viene sovrascritto.
file_nomi = open("pokemon_nomi.txt", "w", encoding="utf-8")

# Scorre la lista dei nomi e scrive un nome per ogni riga.
for nome in nomi_pokemon:
    file_nomi.write(f"{nome}\n")

# Chiude il file di output dopo la scrittura.
file_nomi.close()
# Visualizza la lista dei nomi letti dal CSV.
print(nomi_pokemon)
