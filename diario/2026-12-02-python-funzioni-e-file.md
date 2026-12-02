# ITS2027_CYS

## Report delle lezioni – Cybersecurity 2026-2028

### Lezione del 02/12/2026

**Obiettivo della lezione:** introdurre le funzioni in Python come strumento per organizzare, riutilizzare e rendere modulare il codice. Approfondire il passaggio dei parametri, la restituzione dei valori e l'utilizzo di moduli esterni. Applicare le competenze acquisite alla gestione e all'elaborazione di file CSV e TXT.

### 1. Introduzione alle funzioni

Presentazione del concetto di funzione e delle modalità di definizione e invocazione in Python.

Argomenti affrontati:

- **Definizione di funzione:** utilizzo della parola chiave `def` e organizzazione delle istruzioni in blocchi di codice.
- **Chiamata di funzione:** esecuzione di una funzione attraverso il suo nome.
- **Parametri e argomenti:** passaggio di informazioni alle funzioni.
- **Funzioni con parametri:** utilizzo dei valori ricevuti per eseguire elaborazioni.
- **Valori restituiti:** utilizzo di `return` per restituire risultati al programma chiamante.
- **Parametri con valori predefiniti:** introduzione dei parametri opzionali.
- **Variabili locali:** primo approccio alla gestione delle variabili all'interno delle funzioni.

### 2. Funzioni e modularità del codice

Realizzazione di esempi progressivi per comprendere i vantaggi della suddivisione di un programma in funzioni.

In particolare:

- Creazione di funzioni per la visualizzazione di messaggi.
- Funzioni con uno o più parametri.
- Differenza tra `print()` e `return`: visualizzazione diretta di un risultato e restituzione di un valore utilizzabile successivamente.
- Creazione di funzioni per eseguire operazioni matematiche.
- Organizzazione delle funzioni in moduli Python separati.
- Importazione e utilizzo di funzioni mediante `import`.

### 3. Esercitazioni guidate

Sviluppo collettivo di diversi script per applicare i concetti introdotti.

- **Saluti personalizzati:** definizione e richiamo ripetuto di funzioni, con e senza parametri.
- **Generatore di password:** utilizzo di parametri, manipolazione delle stringhe, slicing e restituzione del risultato.
- **Calcolatrice:** realizzazione di funzioni dedicate alle operazioni aritmetiche e gestione della divisione per zero.
- **Modularizzazione:** separazione delle funzioni matematiche in un modulo esterno (`calcolatrice.py`) e successivo import nel programma principale.

### 4. Introduzione alla gestione dei file CSV

Prima applicazione delle funzioni e delle strutture dati in un contesto di elaborazione di informazioni provenienti da file.

Argomenti affrontati:

- Apertura di file in modalità lettura e scrittura mediante `open()`.
- Utilizzo della codifica UTF-8.
- Lettura sequenziale delle righe di un file.
- Suddivisione dei dati mediante `split()`.
- Pulizia delle stringhe con `strip()`.
- Memorizzazione dei dati in liste e tuple.
- Iterazione sulle informazioni acquisite.
- Scrittura dei risultati in nuovi file mediante `write()`.
- Chiusura dei file con `close()`.

### 5. Esercitazioni pratiche sui file

Sono stati sviluppati due esempi di elaborazione dati:

**Gestione dei prodotti**

- Lettura di un file `prodotti.csv`.
- Estrazione del nome e del prezzo dei prodotti.
- Organizzazione delle informazioni in una lista di tuple.
- Visualizzazione dei dati elaborati.

**Elaborazione dei dati Pokémon**

- Lettura del file `pokemon.csv`.
- Estrazione dei nomi dei Pokémon.
- Memorizzazione dei dati in una lista.
- Esportazione dei nomi in un file di testo `pokemon_nomi.txt`.
- Generazione di una pagina HTML (`pokemon_nomi.html`) contenente l'elenco dei Pokémon con collegamenti a ricerche online.

### 6. Materiale didattico e codice prodotto

| File | Descrizione |
| --- | --- |
| `script01.py` | Definizione e chiamata di funzioni |
| `script02.py` | Funzioni con parametri |
| `script03.py` | Generazione di password e restituzione di valori |
| `script04.py` | Funzioni, `return` e parametri predefiniti |
| `calcolatrice.py` | Modulo con funzioni per le operazioni aritmetiche |
| `script05.py` | Importazione e utilizzo di moduli Python |
| `script06.py` | Lettura ed elaborazione di un file CSV |
| `script07.py` | Estrazione di dati da CSV e scrittura su file TXT |
| `script08.py` | Generazione di una pagina HTML a partire da un file TXT |

### Riepilogo del percorso

La lezione ha introdotto le funzioni come elemento fondamentale per la progettazione di programmi strutturati, riutilizzabili e modulari.

Dopo una prima fase di spiegazione e sviluppo guidato, gli studenti hanno affrontato esempi che hanno permesso di comprendere la differenza tra parametri, argomenti e valori restituiti, fino alla creazione e all'importazione di un modulo Python.

La seconda parte della lezione ha ampliato il campo di applicazione del linguaggio attraverso la lettura e la trasformazione di dati provenienti da file CSV, con produzione di file TXT e HTML.

L'attività ha permesso di collegare variabili, liste, cicli, funzioni e gestione dei file in semplici processi di elaborazione automatizzata delle informazioni.

**Prossimi passi:** consolidamento delle funzioni, approfondimento della gestione dei file e introduzione di ulteriori tecniche di organizzazione e riutilizzo del codice. Applicazione progressiva di queste competenze a scenari di automazione ed elaborazione di dati in ambito cybersecurity.
