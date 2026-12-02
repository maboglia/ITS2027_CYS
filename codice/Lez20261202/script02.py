# Funzione con argomento (parametro).
# Il parametro nome riceve il valore passato quando la funzione viene chiamata.

def saluto_personalizzato(nome):
    # La f-string inserisce nella frase il valore ricevuto nel parametro nome.
    print(f"Ciao {nome}!")
    print("Ci vediamo alla prossima lezione!")

# pass è un'istruzione che non esegue operazioni: permette di lasciare
# temporaneamente vuoto il corpo di una funzione o di un blocco.
def boh():
    pass

# Ogni chiamata passa un argomento diverso alla stessa funzione.
saluto_personalizzato("Marco")
saluto_personalizzato("Anna")
saluto_personalizzato("Luca")
