""" Demo Collections """

def stampa_collezione(collezione):
    """Stampa il tipo e il contenuto della collezione"""
    print(f"Tipo: {type(collezione).__name__}")
    for elemento in collezione:
        print(f"Elemento: {elemento}")



# # Liste
# lista = [1, 2, 3, 4, 5]
# stampa_collezione(lista)

# # Tuple
# tupla = (1, 2, 3, 4, 5)
# stampa_collezione(tupla)

# # Set
# insieme = {1, 2, 3, 4, 5}
# stampa_collezione(insieme)

# Dizionari
dizionario = {"nome": "Alice", "età": 30}

# for coppia in dizionario.items():
#     chiave = coppia[0]
#     valore = coppia[1]
#     print(f"Coppia: {chiave}: {valore}")

for chiave, valore in dizionario.items():
    print(f"Chiave: {chiave}, Valore: {valore}")

# for valore in dizionario.values():
#     print(f"Valore: {valore}")