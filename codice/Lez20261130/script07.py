# la mia prima calcolatrice python

primo = float(input("Inserisci il primo numero: "))
operatore = input("Inserisci l'operatore (+, -, *, /): ")
secondo = float(input("Inserisci il secondo numero: "))

if operatore == "+":
    risultato = primo + secondo
elif operatore == "-":
    risultato = primo - secondo
elif operatore == "*":
    risultato = primo * secondo
elif operatore == "/":
    if secondo != 0:
        risultato = primo / secondo
    else:
        risultato = None
else:
    risultato = "Errore: operatore non valido"


print("-" * 30)

if risultato is not None:
    print("Il risultato è:", risultato)
else:
    print("Errore: operatore non riconosciuto o divisione per zero.")

print("-" * 30)