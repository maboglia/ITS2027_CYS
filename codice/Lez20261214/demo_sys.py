# sys è un modulo per gestire l'ambiente python e le variabili di sistema
import sys

print(f"Versione di Python: {sys.version}")  # Stampa la versione di Python in uso
print(f"Piattaforma: {sys.platform}")  # Stampa la piattaforma su cui è in esecuzione Python

# argomenti della riga di comando
print(f"Argomenti della riga di comando: {sys.argv}")  # Stampa gli argomenti passati al programma Python