# Generatore di password: esempio di funzione con più parametri e valore restituito.
# La funzione riceve nome, cognome e numero.

def genera_password(nome, cognome, numero):
    # nome[1::2] seleziona i caratteri a partire dall'indice 1,
    # procedendo con passo 2 (indici 1, 3, 5, ...).
    # La stessa operazione viene applicata al cognome.
    # str(numero) converte il numero in stringa per poter concatenarlo.
    password = nome[1::2] + cognome[1::2] + str(numero)
    # return restituisce il risultato al punto in cui la funzione è stata chiamata.
    return password

# La funzione viene chiamata con tre argomenti e il valore restituito
# viene assegnato alla variabile password1.
password1 = genera_password("Marco", "Rossi", 1234)
# Visualizza la password generata.
print(f"La password generata è: {password1}")
