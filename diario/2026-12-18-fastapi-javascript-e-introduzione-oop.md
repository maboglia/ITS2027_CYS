# ITS2027_CYS
## Report delle lezioni – Cybersecurity 2026-2028

### Lezione del 18/12/2026

**Obiettivo della lezione:** completare un'applicazione Web basata su Python, FastAPI e SQLite, introducendo la comunicazione tra backend e frontend JavaScript mediante richieste HTTP asincrone. Avviare successivamente lo studio della programmazione orientata agli oggetti (OOP) in Python.

### 1. Completamento del progetto FastAPI

Completamento dell'applicazione sviluppata nella lezione precedente, integrando il servizio REST con un semplice client Web.

Attività svolte:

- Ripresa dell'applicazione FastAPI e dell'endpoint `/automobili`.
- Collegamento al database SQLite `corso_cys.db`.
- Recupero dei record dalla tabella `automobili`.
- Conversione dei risultati del database in una lista di dizionari Python.
- Restituzione dei dati al client in formato JSON.
- Configurazione del middleware CORS (`CORSMiddleware`) per consentire le richieste provenienti da un'origine differente.

### 2. Sviluppo del client JavaScript

Realizzazione di una pagina HTML per visualizzare i dati restituiti dal backend.

Argomenti e strumenti utilizzati:

- Creazione della pagina `automobili.html`.
- Introduzione alla funzione JavaScript `fetch()` per effettuare richieste HTTP.
- Utilizzo delle Promise e della concatenazione di `.then()`.
- Conversione della risposta HTTP in formato JSON mediante `response.json()`.
- Iterazione sulla collezione di automobili ricevuta dal server.
- Creazione dinamica degli elementi HTML mediante `document.createElement()`.
- Inserimento dei dati nelle celle di una tabella HTML.
- Aggiornamento dinamico del DOM mediante `appendChild()`.
- Utilizzo di Pico CSS per la presentazione della tabella.

La pagina Web recupera i dati dall'endpoint FastAPI e costruisce dinamicamente una tabella contenente marca, modello, cilindrata, numero di posti e prezzo delle automobili.

### 3. Introduzione alla programmazione orientata agli oggetti (OOP)

Avvio di un nuovo argomento dedicato alla programmazione a oggetti, attraverso la lettura e il commento delle prime dispense teoriche.

Argomenti introdotti:

- **Classi e oggetti:** differenza tra classe, intesa come modello, e oggetto, inteso come istanza della classe.
- **Definizione delle classi:** utilizzo della parola chiave `class` e convenzione di denominazione PascalCase.
- **Attributi e metodi:** distinzione tra dati e comportamenti associati agli oggetti.
- **Parametro `self`:** riferimento all'istanza corrente e accesso ai suoi attributi e metodi.
- **Costruttore `__init__()`:** inizializzazione degli attributi durante la creazione di un oggetto.
- **Attributi di istanza:** proprietà specifiche di ciascun oggetto.
- **Attributi di classe:** proprietà condivise dalle istanze della stessa classe.
- **Metodi di istanza:** funzioni che operano sui dati dell'oggetto.
- **Metodi di classe:** utilizzo di `@classmethod` e del parametro `cls`.
- **Metodi statici:** introduzione di `@staticmethod` per funzioni organizzate all'interno di una classe.

### 4. Esercitazione pratica: classe Automobile

Realizzazione di una prima classe Python per rappresentare un'automobile.

La classe `Automobile` comprende:

**Attributi di classe**
- `proprietario`: valore condiviso dalle istanze.

**Attributi di istanza**
- `marca`
- `modello`
- `colore`
- `velocita`

**Costruttore**
- Definizione del metodo `__init__()` con parametri per inizializzare le caratteristiche dell'automobile.
- Utilizzo di valori predefiniti per alcuni attributi.

**Metodi**
- `accendiMotore()`: visualizzazione dell'accensione del motore.
- `spegni()`: visualizzazione dello spegnimento.
- `accelera(incremento)`: aggiornamento della velocità dell'automobile.

Sono state create due istanze distinte della classe, rappresentanti una Fiat Panda e una Toyota Corolla, verificando il comportamento dei rispettivi attributi e metodi.

L'esercitazione ha inoltre mostrato la possibilità di aggiungere dinamicamente un attributo a una singola istanza, senza modificare la definizione della classe.

### 5. Materiale didattico e codice prodotto

| File | Descrizione |
|---|---|
| `main.py` | Backend FastAPI con endpoint per il recupero delle automobili e configurazione CORS |
| `automobili.html` | Client HTML/JavaScript con richiesta fetch e visualizzazione dinamica dei dati |
| `corso_cys.db` | Database SQLite utilizzato dall'applicazione |
| `automobile.py` | Prima implementazione della classe Automobile |
| `01_classes.md` | Introduzione a classi e oggetti |
| `02_Creating_Classes.md` | Definizione e struttura delle classi |
| `03_Constructors.md` | Costruttori e inizializzazione degli attributi |
| `04_Class_vs_Instance_Attributes.md` | Attributi di classe e di istanza |
| `05_Class_vs_Instance_Methods.md` | Metodi di istanza, di classe e statici |

### Riepilogo del percorso

La prima parte della lezione ha completato il progetto di integrazione tra backend e frontend, realizzando un'applicazione nella quale Python e FastAPI espongono i dati di un database SQLite attraverso un endpoint REST, mentre JavaScript li recupera mediante `fetch()` e li presenta dinamicamente in una pagina Web.

È stato così realizzato un primo esempio completo di comunicazione tra componenti software differenti, comprendendo database, backend, protocollo HTTP, formato JSON e frontend.

Nella seconda parte è stato avviato lo studio della programmazione orientata agli oggetti. Attraverso la classe `Automobile` sono stati introdotti i concetti fondamentali di classe, istanza, attributo, metodo e costruttore, ponendo le basi per una diversa modalità di organizzazione e progettazione del codice.

**Prossimi passi:** proseguimento dello studio della programmazione orientata agli oggetti, approfondendo incapsulamento, ereditarietà, polimorfismo e composizione. Successivamente, applicazione della OOP alla modellazione di entità e risorse, anche in relazione allo sviluppo di API REST con FastAPI e Pydantic.