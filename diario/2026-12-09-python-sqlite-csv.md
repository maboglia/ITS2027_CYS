# ITS2027_CYS
## Report delle lezioni – Cybersecurity 2026-2028

### Lezione del 09/12/2026

**Obiettivo della lezione:** introdurre l'interazione tra Python e un database relazionale SQLite, attraverso la creazione di tabelle, la lettura di dati da file CSV e il loro inserimento nel database. Applicare inoltre le strutture dati Python per individuare valori univoci e organizzare informazioni.

### 1. Introduzione a SQLite e ai database relazionali

Introduzione pratica all'utilizzo di SQLite come database relazionale integrabile direttamente nei programmi Python.

Argomenti affrontati:

- **Modulo `sqlite3`:** importazione e utilizzo della libreria standard Python per interagire con SQLite.
- **Connessione al database:** utilizzo di `sqlite3.connect()` per creare o aprire un database.
- **Cursor:** creazione di un cursore per eseguire istruzioni SQL.
- **Creazione delle tabelle:** utilizzo di `CREATE TABLE IF NOT EXISTS`.
- **Tipi di dato SQL:** introduzione a `TEXT` e `INTEGER`.
- **Vincoli:** utilizzo di `NOT NULL`, `PRIMARY KEY` e `AUTOINCREMENT`.
- **Persistenza:** utilizzo di `commit()` per confermare le modifiche e `close()` per chiudere la connessione.

### 2. Lettura e parsing di file CSV

Ripresa e applicazione dei concetti di gestione dei file attraverso il modulo standard `csv`.

Argomenti affrontati:

- Importazione del modulo `csv`.
- Apertura di file in modalità lettura con codifica UTF-8.
- Utilizzo di `csv.reader()` per leggere i dati strutturati.
- Gestione dell'intestazione mediante `next(reader)`.
- Iterazione sulle righe del file.
- Assegnazione dei campi letti a variabili.
- Conversione dei dati testuali in valori numerici mediante `int()`.

### 3. Inserimento dei dati nel database

Sviluppo di uno script Python per trasferire le informazioni contenute in un file CSV all'interno di una tabella SQLite.

Attività svolte:

- Lettura del file `games.csv`.
- Estrazione dei campi relativi a nome del gioco, genere, produttore, piattaforma originale e anno.
- Conversione dell'anno in formato numerico.
- Preparazione delle istruzioni SQL `INSERT INTO`.
- Utilizzo dei parametri `?` per passare i valori alla query.
- Inserimento progressivo dei record nel database.
- Conferma delle operazioni mediante `commit()`.

Particolare attenzione è stata dedicata all'utilizzo delle query parametrizzate, evitando di concatenare direttamente i valori provenienti dal file all'interno delle istruzioni SQL.

### 4. Utilizzo degli insiemi (`set`) e individuazione dei valori univoci

Introduzione pratica agli insiemi Python attraverso l'analisi dei generi dei videogiochi presenti nel CSV.

Argomenti affrontati:

- Creazione di un insieme mediante `set()`.
- Inserimento degli elementi con `add()`.
- Proprietà degli insiemi: assenza di duplicati.
- Utilizzo degli insiemi per individuare valori distinti.
- Iterazione sugli elementi dell'insieme.
- Inserimento dei valori univoci in una tabella dedicata.

L'esercizio ha permesso di applicare una struttura dati Python a un problema concreto di organizzazione e normalizzazione delle informazioni.

### 5. Organizzazione dei dati nel database

Creazione di una seconda tabella denominata `genres`, destinata a contenere i generi dei videogiochi.

La tabella prevede:
- Campo `id` come chiave primaria autoincrementale.
- Campo `genre` di tipo `TEXT`.
- Vincolo `NOT NULL`.
- Vincolo `UNIQUE` per impedire l'inserimento di generi duplicati.

È stato inoltre introdotto l'utilizzo del costrutto `with` per gestire automaticamente la connessione al database e la sua chiusura al termine delle operazioni.

### 6. Materiale didattico e codice prodotto

| File | Descrizione |
|---|---|
| `script_database.py` | Creazione del database e della tabella `games` |
| `estrattore.py` | Lettura del CSV e inserimento dei record nella tabella `games` |
| `estrattore_genres.py` | Individuazione dei generi univoci e inserimento nella tabella `genres` |
| `games.csv` | Dataset di videogiochi utilizzato per le esercitazioni |
| `games.db` | Database SQLite con le tabelle `games` e `genres` |

### Riepilogo del percorso

La lezione ha introdotto un primo esempio concreto di integrazione tra Python e un database relazionale.

Partendo da un dataset CSV contenente informazioni sui videogiochi, gli studenti hanno affrontato il processo di acquisizione, trasformazione e memorizzazione dei dati attraverso script Python e istruzioni SQL.

Sono stati consolidati diversi concetti già affrontati nelle lezioni precedenti: variabili, cicli, liste, insiemi, funzioni e gestione dei file.

Il lavoro ha inoltre introdotto alcuni concetti fondamentali dei database relazionali, tra cui tabelle, campi, chiavi primarie e vincoli di integrità.

Particolare rilevanza assume l'utilizzo delle query parametrizzate, che costituisce una prima introduzione a pratiche di programmazione più sicure nella gestione dei dati.

**Prossimi passi:** approfondimento delle operazioni CRUD (Create, Read, Update, Delete), interrogazioni SQL con filtri e ordinamenti, relazione tra tabelle e utilizzo di Python per interrogare ed elaborare i dati di un database. Successivamente, applicazione di queste competenze a scenari di gestione e analisi dei dati in ambito cybersecurity.