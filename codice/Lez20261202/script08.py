# Apre il file di testo che contiene i nomi dei Pokémon, in modalità lettura.
file_nomi = open("pokemon_nomi.txt", "r", encoding="utf-8")

# Crea/apre il file HTML in modalità scrittura.
# Il file generato potrà essere aperto con un browser.
nomi_html = open("pokemon_nomi.html", "w", encoding="utf-8")


# Scrive la struttura iniziale del documento HTML.
nomi_html.write("<html>\n")
nomi_html.write("<head>\n")
nomi_html.write("<title>Elenco Pokemon</title>\n")
nomi_html.write("</head>\n")
nomi_html.write("<body>\n") 

# Inserisce il titolo principale della pagina.
nomi_html.write("<h1>Elenco Pokemon</h1>\n")

# Legge il file di testo una riga alla volta.
for riga in file_nomi:
    # Rimuove il carattere di fine riga e assegna il nome alla variabile nome.
    nome = riga.strip()
    # Scrive un paragrafo HTML contenente un collegamento a una ricerca Google.
    # La f-string inserisce il nome del Pokémon sia nell'URL sia nel testo del link.
    nomi_html.write(f"<p><a href='https://www.google.com/search?q={nome}' target='_blank'>{nome}</a></p>\n")

# Chiude i tag del documento HTML.
nomi_html.write("</body>\n")
nomi_html.write("</html>\n")    

# Chiude il file HTML dopo aver completato la scrittura.
nomi_html.close()
