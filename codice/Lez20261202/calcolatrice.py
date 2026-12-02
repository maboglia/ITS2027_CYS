# Modulo calcolatrice: raccoglie funzioni riutilizzabili per le operazioni aritmetiche.
# Ogni funzione riceve due argomenti e restituisce il risultato dell'operazione.

def somma(a, b):
    # Restituisce la somma dei due valori ricevuti.
    return a + b

def sottrazione(a, b):
    # Restituisce la differenza tra il primo e il secondo valore.
    return a - b

def moltiplicazione(a, b):
    # Restituisce il prodotto dei due valori.
    return a * b

def divisione(a, b):
    # Prima di dividere, controlla che il divisore non sia zero.
    if b == 0:
        # In caso di divisore nullo, restituisce un messaggio di errore.
        return "Errore: divisione per zero"
    # Se il divisore è diverso da zero, esegue e restituisce la divisione.
    return a / b
