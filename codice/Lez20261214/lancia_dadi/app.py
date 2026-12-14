import time

NUM_LANCI = 10_000_000
vittorie = 0


def lancia_dado():
    import random
    return random.randint(1, 6)


start = time.time()
for i in range(NUM_LANCI):
    
    dado1 = lancia_dado()
    dado2 = lancia_dado()

    if dado1 == dado2:
        # print(f"Hai vinto con una coppia di {dado1}" )
        vittorie += 1
    else:
        pass
        # print(f"Non hai vinto, sono usciti {dado1} e {dado2}")    

percentuale = vittorie / NUM_LANCI * 100
print(f"Hai giocato {NUM_LANCI} volte.")
print(f"Hai vinto {vittorie} volte")
print(f"La percentuale di successo è: {percentuale:.2f}%")
end = time.time()
print(f"Tempo impiegato: {end - start:.2f} secondi")