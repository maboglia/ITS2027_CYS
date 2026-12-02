# Funzione per calcolare la somma
# 
# 
def somma(numero1, numero2):    
    risultato = numero1 + numero2    
    print(f"La somma è: {risultato}")
    
# Chiamata della funzione

somma(10, 5)
somma(20, 30)


# Funzione che restituisce la somma
def addizione(numero1, numero2):    
    risultato = numero1 + numero2    
    return risultato

# Memorizziamo il risultato restituito
# 
totale = addizione(10, 5)

# Utilizziamo il risultato
# 
print(f"Il totale è: {totale}")


# Il parametro lingua ha un valore predefinito

def saluta(nome, lingua="italiano"):    
    if lingua == "italiano":        
        print(f"Ciao {nome}!")    
    elif lingua == "inglese":        
        print(f"Hello {nome}!")
        
# Utilizza il valore predefinito

saluta("Luca")
# Utilizza il valore specificato

saluta("John", "inglese")
