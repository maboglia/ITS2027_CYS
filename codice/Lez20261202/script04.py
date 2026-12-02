# Esempi di funzioni: stampa di un risultato, restituzione di un valore
# e utilizzo di parametri con valori predefiniti.

# Funzione per calcolare e visualizzare la somma.
# I parametri numero1 e numero2 rappresentano gli addendi.
def somma(numero1, numero2):    
    # Calcola la somma e la memorizza in una variabile locale.
    risultato = numero1 + numero2    
    # Visualizza il risultato: questa funzione stampa, ma non restituisce il valore.
    print(f"La somma è: {risultato}")

# Chiamata della funzione con due coppie di argomenti.
somma(10, 5)
somma(20, 30)


# Funzione che restituisce la somma invece di limitarsi a stamparla.
def addizione(numero1, numero2):    
    risultato = numero1 + numero2    
    # return consente al programma chiamante di utilizzare il risultato.
    return risultato

# Memorizziamo nella variabile totale il valore restituito dalla funzione.
totale = addizione(10, 5)

# Utilizziamo il risultato restituito, visualizzandolo.
print(f"Il totale è: {totale}")


# Il parametro lingua ha un valore predefinito.
# Se non viene specificato nella chiamata, viene utilizzato "italiano".
def saluta(nome, lingua="italiano"):    
    # Se lingua vale "italiano", viene visualizzato il saluto in italiano.
    if lingua == "italiano":        
        print(f"Ciao {nome}!")    
    # Altrimenti, se lingua vale "inglese", viene visualizzato il saluto inglese.
    elif lingua == "inglese":        
        print(f"Hello {nome}!")

# Utilizza il valore predefinito del parametro lingua.
saluta("Luca")
# Passa esplicitamente il valore "inglese" come secondo argomento.
saluta("John", "inglese")
