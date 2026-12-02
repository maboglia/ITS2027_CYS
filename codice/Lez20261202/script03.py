# generatore di password

def genera_password(nome, cognome, numero):
    password = nome[1::2] + cognome[1::2] + str(numero)
    return password

password1 = genera_password("Marco", "Rossi", 1234)
print(f"La password generata è: {password1}")
