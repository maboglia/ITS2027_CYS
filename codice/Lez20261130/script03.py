# acquisire dati da tastiera

nome = input("Ciao, come ti chiami? ")
eta = input("Quanti anni hai? ")
anno_di_nascita = input("In che anno sei nato? ")

anno_di_nascita = int(anno_di_nascita)
anno_corrente = 2026
eta_calcolata = anno_corrente - anno_di_nascita


print("Ciao", nome)
print("Hai", eta, "anni")
print("Sei nato nel", anno_di_nascita)
print("La tua età calcolata è:", eta_calcolata)

print(f"Ciao {nome}, hai {eta} anni, sei nato nel {anno_di_nascita} e la tua età calcolata è: {eta_calcolata}.")