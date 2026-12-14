""" Number Guessing Game """

import random

def number_guessing_game():
    print("🦁🦁Gioco indovina il numero🦁🦁")
    
    # Genera il numero
    limite_inferiore = 1
    limite_superiore = 100
    
    numero_segreto = random.randint(limite_inferiore, limite_superiore)
    
    tentativi = 0
    indovinato = False
    
    print(f"Indovina il numero compreso tra {limite_inferiore} e {limite_superiore}")
    
    # ciclo di gioco
    while not indovinato:
        try:
            
            tentativo_utente = int(input("Indovina il numero: "))
            tentativi += 1
            
            if tentativo_utente < limite_inferiore or tentativo_utente > limite_superiore:
                print(f"Hey! devi inserire un numero compreso tra {limite_inferiore} e {limite_superiore}")
                continue            
            
            # logica del gioco
            if tentativo_utente < numero_segreto:
                print("Troppo basso. RIPROVA!")
            elif tentativo_utente > numero_segreto:
                print("Troppo alto. RIPROVA!")
            else:
                indovinato = True
                print(f"Congratulazioni! Hai indovinato il numero {numero_segreto} in {tentativi} tentativi.")    
            
        except ValueError:
            print(f"Inserisci un numero intero valido")
            
number_guessing_game()