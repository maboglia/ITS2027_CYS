# tipi di dato e conversione (casting)

eta = "25"

print("Tipo di dato di eta:", type(eta))

eta = int(eta)
eta += 1

print("Età del presidente", eta)

temperatura = "36.5"
print("Tipo di dato di temperatura:", type(temperatura))

temperatura = float(temperatura)
print("Temperatura:", temperatura)
print("Tipo di dato di temperatura:", type(temperatura))

utente_verificato = bool("")
print("Utente verificato:", utente_verificato)
print("Tipo di dato di utente_verificato:", type(utente_verificato))

file_not_found = str(404)
print("File not found:", file_not_found)
print("Tipo di dato di file_not_found:", type(file_not_found))