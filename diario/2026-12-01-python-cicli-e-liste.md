# ITS2027_CYS

## Report delle lezioni – Cybersecurity 2026-2028

### Lezione del 01/12/2026

**Obiettivo della lezione:** introdurre le strutture iterative e consolidare l'utilizzo delle condizioni, delle variabili e delle liste attraverso esercizi progressivi e un'attività pratica di programmazione.

### 1. Introduzione ai cicli e alle strutture iterative

Presentazione e applicazione delle strutture iterative in Python, con particolare riferimento ai cicli `for` e `while`.

Argomenti affrontati:

- **Ciclo `for`:** esecuzione ripetuta di istruzioni e utilizzo della funzione `range()`.
- **Cicli annidati:** utilizzo di un ciclo all'interno di un altro ciclo.
- **Ciclo `while`:** ripetizione delle istruzioni fino al verificarsi di una determinata condizione.
- **Variabili di controllo:** utilizzo di variabili booleane per gestire la prosecuzione o l'interruzione di un ciclo.
- **Condizioni:** utilizzo delle strutture `if` ed `else` all'interno dei cicli.

### 2. Esercizi guidati sui cicli

Sviluppo collettivo di alcuni esercizi per comprendere il funzionamento delle iterazioni.

- **Tabellina e cicli annidati:** realizzazione di una tabella di moltiplicazione mediante due cicli `for`, con visualizzazione dei risultati organizzati in righe e colonne.
- **Scansione di valori numerici:** utilizzo di un ciclo `for` per attraversare una lista di voti, calcolare la somma e determinare la media.
- **Scansione di stringhe:** iterazione sugli elementi di una lista di frutti e visualizzazione dei relativi valori.

### 3. Introduzione alle liste (`list`)

Presentazione delle liste come strutture dati utilizzate per raccogliere e organizzare più elementi all'interno di una singola variabile.

Argomenti affrontati:

- Creazione e inizializzazione di una lista.
- Accesso e iterazione sugli elementi mediante il ciclo `for`.
- Inserimento di nuovi elementi con `append()` e `insert()`.
- Rimozione di elementi mediante `remove()`.
- Utilizzo di `len()` per determinare il numero di elementi.
- Applicazione delle liste per raccogliere e gestire dati inseriti dall'utente.

### 4. Esercizio pratico: gestione di una lista della spesa

Realizzazione guidata di un programma interattivo che consente all'utente di inserire una serie di prodotti.

Il programma utilizza:

- Un ciclo `while` per richiedere ripetutamente nuovi prodotti.
- Una condizione per verificare l'inserimento del carattere `Q` come comando di uscita.
- Una lista per memorizzare gli elementi inseriti.
- I metodi `append()` e `strip()` per aggiungere e normalizzare i dati.
- Un ciclo `for` per visualizzare il contenuto della lista al termine dell'inserimento.

### 5. Numeri e valori casuali

Introduzione al modulo standard `random` attraverso semplici esempi:

- Importazione del modulo mediante `import random`.
- Generazione di numeri casuali con `random.randint()`.
- Selezione casuale di un elemento da una lista mediante `random.choice()`.

L'esercizio ha permesso di introdurre il concetto di scelta casuale, successivamente utilizzato nell'attività applicativa.

### 6. Esercitazione individuale e a coppie: Sasso, Carta, Forbice

Gli studenti hanno sviluppato autonomamente, oppure in collaborazione con il compagno di banco, un semplice gioco di **Sasso, Carta, Forbice**.

L'attività ha avuto l'obiettivo di consolidare e integrare i concetti affrontati durante la lezione, applicandoli alla realizzazione di un programma interattivo.

Elementi di programmazione coinvolti:

- Utilizzo delle variabili per memorizzare le mosse.
- Utilizzo delle liste per rappresentare le possibili scelte del gioco.
- Generazione di scelte casuali mediante il modulo `random`.
- Utilizzo delle condizioni `if`, `elif` ed `else` per determinare il risultato della partita.
- Utilizzo dei cicli per consentire lo svolgimento di più turni.
- Gestione dell'input dell'utente e visualizzazione dei risultati.

L'esercitazione ha rappresentato un primo momento di applicazione integrata dei concetti di programmazione, richiedendo agli studenti di organizzare autonomamente la soluzione di un problema attraverso istruzioni e strutture logiche.

### 7. Materiale didattico e codice prodotto

| Script | Descrizione |
| --- | --- |
| `script01.py` | Cicli `for` annidati e generazione della tabella di moltiplicazione |
| `script02.py` | Iterazione su una lista numerica, calcolo della somma e della media |
| `script03.py` | Iterazione su una lista di stringhe e manipolazione degli elementi |
| `script04.py` | Ciclo `while`, acquisizione dati e gestione di una lista della spesa |
| `script05.py` | Modulo `random`, generazione di numeri casuali e scelta di elementi da una lista |

### Riepilogo del percorso

La lezione ha introdotto le strutture iterative e le liste, ampliando gli strumenti di programmazione acquisiti nelle precedenti attività.

Dopo una prima fase di spiegazione ed esercitazione guidata, gli studenti hanno applicato i concetti attraverso la realizzazione di piccoli programmi e, successivamente, mediante lo sviluppo del gioco Sasso, Carta, Forbice.

L'attività ha favorito il passaggio dalla scrittura di singole istruzioni alla costruzione di programmi articolati, nei quali variabili, condizioni, cicli e strutture dati collaborano per risolvere un problema.

**Prossimi passi:** consolidamento dei cicli e delle liste, approfondimento delle operazioni sulle collezioni e introduzione delle funzioni per organizzare il codice in blocchi riutilizzabili. Successivamente, applicazione di queste competenze a semplici scenari di automazione e analisi di dati in ambito cybersecurity.
