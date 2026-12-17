# ITS2027_CYS
## Report delle lezioni – Cybersecurity 2026-2028

### Lezione del 14/12/2026

**Obiettivo della lezione:** approfondire le principali strutture dati di Python, consolidare la programmazione modulare e introdurre gli strumenti per interagire con il sistema operativo e gestire ambienti di sviluppo isolati. Applicare le conoscenze attraverso esercitazioni pratiche.

### 1. Approfondimento delle collezioni Python

Lettura e commento delle dispense dedicate alle principali strutture dati del linguaggio.

Argomenti affrontati:

- **Liste (`list`):** sequenze ordinate e modificabili, accesso agli elementi e gestione delle collezioni.
- **Tuple (`tuple`):** sequenze ordinate e immutabili, utilizzo per rappresentare insiemi di dati che non devono essere modificati.
- **Insiemi (`set`):** collezioni di elementi univoci, eliminazione dei duplicati e operazioni insiemistiche.
- **Dizionari (`dict`):** organizzazione dei dati attraverso coppie chiave-valore, accesso, modifica e iterazione.
- **Metodi e operazioni:** utilizzo delle principali funzionalità offerte dalle diverse collezioni.
- **Iterazione:** utilizzo dei cicli per attraversare e analizzare le strutture dati.

Particolare attenzione è stata dedicata alle differenze tra le collezioni, alle caratteristiche di mutabilità e alle situazioni nelle quali ciascuna struttura risulta più appropriata.

### 2. Programmazione modulare e variabile `__name__`

Approfondimento dell'organizzazione del codice in moduli separati e delle modalità di esecuzione dei programmi Python.

Argomenti affrontati:

- Creazione e importazione di moduli Python.
- Utilizzo di `import` e `from ... import`.
- Differenza tra esecuzione diretta di un file e importazione come modulo.
- Significato della variabile speciale `__name__`.
- Utilizzo della condizione `if __name__ == "__main__":`.
- Separazione tra funzioni riutilizzabili e codice di avvio dell'applicazione.
- Introduzione alla funzione `main()` come punto di ingresso organizzativo del programma.

L'obiettivo è comprendere come organizzare applicazioni composte da più file, evitando l'esecuzione involontaria di istruzioni quando un modulo viene importato.

### 3. Ambienti virtuali Python – venv

Introduzione agli ambienti virtuali come strumento per isolare le dipendenze dei diversi progetti.

Argomenti affrontati:

- Motivazioni e vantaggi degli ambienti virtuali.
- Creazione di un ambiente mediante `python -m venv`.
- Attivazione e disattivazione dell'ambiente.
- Verifica dell'interprete Python effettivamente utilizzato.
- Installazione dei pacchetti mediante `pip`.
- Differenza tra `pip list` e `pip freeze`.
- Generazione del file `requirements.txt`.
- Ricostruzione dell'ambiente mediante `pip install -r requirements.txt`.
- Integrazione dell'ambiente virtuale con Visual Studio Code.
- Esclusione della cartella `.venv` dal repository Git attraverso `.gitignore`.

Sono state illustrate le procedure operative per Linux, macOS e Windows.

### 4. Interazione con il sistema operativo – Modulo os

Introduzione al modulo standard `os`, che consente ai programmi Python di interagire con il file system e ottenere informazioni sull'ambiente operativo.

Argomenti affrontati:

- Individuazione della directory corrente con `os.getcwd()`.
- Elenco di file e cartelle mediante `os.listdir()`.
- Verifica dell'esistenza di file e directory.
- Creazione di cartelle con `os.mkdir()`.
- Rimozione di directory vuote con `os.rmdir()`.
- Gestione dei percorsi con `os.path`.
- Accesso alle variabili d'ambiente con `os.getenv()`.
- Introduzione all'esecuzione di comandi di sistema mediante `os.system()`.

È stata inoltre evidenziata la possibilità di utilizzare `pathlib` come alternativa moderna per la gestione dei percorsi e `subprocess` per l'esecuzione controllata di comandi esterni.

### 5. Interazione con l'interprete – Modulo sys

Presentazione del modulo `sys`, dedicato all'interazione con l'interprete Python e con il suo ambiente di esecuzione.

Argomenti affrontati:

- Informazioni sulla versione Python mediante `sys.version`.
- Identificazione della piattaforma con `sys.platform`.
- Gestione degli argomenti da riga di comando attraverso `sys.argv`.
- Accesso ai percorsi di ricerca dei moduli con `sys.path`.
- Terminazione controllata del programma con `sys.exit()`.
- Introduzione ai flussi standard di input e output: `stdin`, `stdout` e `stderr`.
- Introduzione a `sys.getsizeof()` per ottenere informazioni sulla dimensione degli oggetti.

### 6. Esercitazioni pratiche

Sviluppo di diversi programmi per applicare i concetti affrontati.

**Dimostrazione delle collezioni**

Realizzazione di uno script per visualizzare il tipo e il contenuto delle diverse strutture dati. Approfondimento dell'iterazione sui dizionari attraverso i metodi `items()` e `values()` e l'estrazione delle coppie chiave-valore.

**Gestione dello scontrino di un bar**

Realizzazione di un programma interattivo che utilizza un dizionario per rappresentare il menu del bar, associando a ciascun prodotto il relativo prezzo.

Il programma permette di:
- Visualizzare il menu e i prezzi.
- Selezionare i prodotti da aggiungere allo scontrino.
- Memorizzare gli acquisti in una lista.
- Calcolare progressivamente il totale.
- Gestire prodotti non presenti nel menu.
- Stampare lo scontrino finale.

**Gioco Indovina il numero**

Realizzazione di un gioco nel quale l'utente deve indovinare un numero casuale compreso tra 1 e 100.

Sono stati applicati:
- Modulo `random` per generare il numero segreto.
- Ciclo `while` per gestire i tentativi.
- Strutture condizionali per confrontare il numero inserito con quello da indovinare.
- Gestione delle eccezioni mediante `try` ed `except ValueError`.
- Utilizzo di `continue` per gestire gli inserimenti fuori intervallo.
- Conteggio dei tentativi effettuati.

**Simulazione statistica del lancio dei dadi**

Realizzazione di una simulazione di 10 milioni di lanci di una coppia di dadi.

Il programma:
- Genera due valori casuali compresi tra 1 e 6.
- Verifica la condizione di vittoria quando i due dadi presentano lo stesso valore.
- Conta il numero di vittorie.
- Calcola la percentuale di successo.
- Misura il tempo di esecuzione mediante il modulo `time`.

L'esercizio introduce un primo esempio di simulazione numerica e analisi statistica attraverso Python.

### 7. Materiale didattico e codice prodotto

| Materiale | Descrizione |
|---|---|
| `01_Lists.pdf` | Approfondimento sulle liste |
| `15_Tuples.pdf` | Tuple e caratteristiche di immutabilità |
| `18_Sets.pdf` | Insiemi e operazioni insiemistiche |
| `19_Dictionaries.pdf` | Dizionari e coppie chiave-valore |
| `000_name_main.pdf` | Organizzazione dei moduli e variabile `__name__` |
| `000_virtual_environment_venv.pdf` | Creazione e gestione degli ambienti virtuali |
| `001_os.pdf` | Interazione con il sistema operativo |
| `002_sys.pdf` | Interazione con l'interprete Python |
| `demo_collections.py` | Dimostrazione delle collezioni |
| `scontrino_bar.py` | Gestione di uno scontrino mediante liste e dizionari |
| `number_guessing/app.py` | Gioco Indovina il numero |
| `lancia_dadi/app.py` | Simulazione statistica di lanci di dadi |
| `modulo1.py`, `modulo2.py` | Esempio di programmazione modulare |
| `demo_os.py` | Esempi di utilizzo del modulo os |
| `demo_sys.py` | Esempi di utilizzo del modulo sys |

### Riepilogo del percorso

La lezione ha ampliato le competenze Python introducendo strumenti utili per lo sviluppo di programmi più strutturati e per l'interazione con l'ambiente operativo.

La prima parte è stata dedicata alle collezioni, approfondendo le differenze tra liste, tuple, insiemi e dizionari. La seconda parte ha affrontato la modularizzazione del codice, la gestione degli ambienti virtuali e l'utilizzo dei moduli `os` e `sys`.

Le esercitazioni hanno permesso di applicare le conoscenze attraverso programmi interattivi, simulazioni e gestione di dati strutturati.

Particolare rilevanza assume l'introduzione degli ambienti virtuali e degli strumenti di interazione con il sistema operativo: competenze necessarie per organizzare correttamente progetti Python e sviluppare successivamente script di automazione in ambito cybersecurity.

**Prossimi passi:** consolidamento delle collezioni, approfondimento della gestione dei dati strutturati e introduzione di ulteriori strumenti per l'automazione. Progressiva applicazione delle competenze alla gestione di file, informazioni di sistema e dati provenienti da scenari di sicurezza informatica.