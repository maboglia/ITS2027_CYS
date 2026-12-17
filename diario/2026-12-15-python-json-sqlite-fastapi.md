# ITS2027_CYS
## Report delle lezioni – Cybersecurity 2026-2028

### Lezione del 15/12/2026

**Obiettivo della lezione:** approfondire la serializzazione dei dati in formato JSON, integrare Python con un database SQLite e introdurre lo sviluppo di API REST mediante FastAPI. Realizzare un primo servizio Web capace di esporre dati provenienti da un database attraverso endpoint HTTP.

### 1. Dizionari Python e serializzazione JSON

Approfondimento dell'utilizzo dei dizionari Python e introduzione al formato JSON per rappresentare e scambiare informazioni strutturate.

Argomenti affrontati:

- Creazione e gestione di dizionari mediante `{}` e `dict()`.
- Organizzazione dei dati attraverso coppie chiave-valore.
- Introduzione al modulo standard `json`.
- Serializzazione di un dizionario mediante `json.dumps()`.
- Utilizzo del parametro `indent` per formattare l'output.
- Differenza tra un dizionario Python e la sua rappresentazione testuale JSON.

**Esercizio:** creazione di un dizionario contenente i capoluoghi di alcune regioni italiane e conversione in formato JSON.

### 2. Interazione con SQLite e trasformazione dei risultati

Ripresa dell'interazione con il database SQLite, approfondendo l'estrazione dei dati e la loro trasformazione in strutture compatibili con JSON.

Argomenti affrontati:

- Connessione al database mediante `sqlite3.connect()`.
- Creazione del cursore ed esecuzione di query SQL.
- Utilizzo di `SELECT` per recuperare i record della tabella `automobili`.
- Lettura dei risultati mediante `fetchall()`.
- Configurazione di `conn.row_factory = sqlite3.Row`.
- Accesso ai campi dei record attraverso il nome delle colonne.
- Conversione delle righe del database in dizionari Python mediante `dict(row)`.
- Utilizzo delle list comprehension per trasformare collezioni di record.
- Serializzazione dei risultati mediante `json.dumps()`.
- Chiusura della connessione al database.

È stata inoltre mostrata un'alternativa basata sull'utilizzo di `zip()` per associare i nomi delle colonne ai valori restituiti dal database.

### 3. Introduzione alle API REST con FastAPI

Introduzione al framework FastAPI per la realizzazione di servizi Web e API mediante Python.

Argomenti affrontati:

- Importazione di `FastAPI` e creazione dell'istanza applicativa.
- Configurazione dei metadati dell'applicazione: titolo, descrizione e versione.
- Definizione degli endpoint mediante decoratori.
- Utilizzo di `@app.get()` per esporre risorse attraverso richieste HTTP GET.
- Creazione di un endpoint principale `/`.
- Restituzione di dati in formato JSON.
- Creazione di un endpoint `/automobili` per esporre i dati provenienti dal database SQLite.
- Utilizzo di Uvicorn come server ASGI per eseguire l'applicazione.
- Configurazione dell'indirizzo di ascolto, della porta e della modalità di ricaricamento automatico (`reload=True`).

### 4. Realizzazione di un servizio API per le automobili

Sviluppo di una prima applicazione FastAPI che integra un database SQLite e restituisce i record della tabella `automobili`.

Il servizio prevede:

- Apertura della connessione al database `corso_cys.db`.
- Esecuzione della query `SELECT * FROM automobili`.
- Recupero dei record.
- Trasformazione dei risultati in una lista di dizionari.
- Restituzione della lista come risposta dell'endpoint HTTP.

L'esercizio permette di comprendere il percorso completo di una richiesta: il client invia una richiesta HTTP, l'applicazione Python interroga il database e restituisce i dati al client in formato JSON.

### 5. Materiale didattico e codice prodotto

| File | Descrizione |
|---|---|
| `capisci_json.py` | Creazione di dizionari e serializzazione JSON mediante `json.dumps()` |
| `automobili.py` | Lettura dei dati SQLite e conversione dei record in JSON |
| `main.py` | Applicazione FastAPI con endpoint `/` e `/automobili` |
| `corso_cys.db` | Database SQLite utilizzato nell'esercitazione |

### Riepilogo del percorso

La lezione ha introdotto un nuovo livello di complessità nello sviluppo Python, passando dalla realizzazione di script autonomi alla costruzione di un servizio Web capace di comunicare con un database.

Sono stati collegati diversi concetti già affrontati: dizionari, liste, list comprehension, moduli, gestione delle connessioni SQLite e serializzazione JSON.

L'introduzione di FastAPI ha permesso di comprendere il ruolo delle API nella comunicazione tra applicazioni, distinguendo la logica di elaborazione dei dati dalla loro esposizione attraverso un'interfaccia HTTP.

L'esercitazione costituisce un primo passo verso lo sviluppo backend e l'integrazione tra applicazioni, database e servizi Web.

**Prossimi passi:** approfondimento delle API REST, gestione dei parametri delle richieste, validazione dei dati, utilizzo dei modelli Pydantic e gestione delle eccezioni HTTP. Successivamente, introduzione dei controlli di sicurezza delle API, dell'autenticazione e dell'autorizzazione, con particolare attenzione alla protezione dei dati esposti dai servizi.