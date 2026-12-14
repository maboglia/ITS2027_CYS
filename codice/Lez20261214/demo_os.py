import os

print(os.getcwd())  # Stampa la directory corrente

if os.path.exists("modulo1.py"):
    print("Il file modulo1.py esiste nella directory corrente.")
    

cartelle = ["cartella1", "cartella2", "cartella3"]

for cartella in cartelle:
    if not os.path.exists(cartella):
        os.mkdir(cartella)
        print(f"Creata la cartella: {cartella}")
    else:
        print(f"La cartella {cartella} esiste già.")
    
# os.mkdir("nuova_cartella")  # Crea una nuova cartella chiamata "nuova_cartella"


os.rmdir("cartella1")  # Rimuove la cartella "cartella1" se è vuota

print(os.listdir())  # Stampa il contenuto della directory corrente

print(os.getenv("HOME"))  # Restituisce il valore della variabile d'ambiente HOME
print(os.getenv("PATH"))  # Restituisce il valore della variabile d'ambiente PATH

# ve l'ho detto che è un metodo deprecato!!
os.system("ls -l")  # Esegue il comando "ls -l" nel terminale
