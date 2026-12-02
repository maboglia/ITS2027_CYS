
file_nomi = open("pokemon_nomi.txt", "r", encoding="utf-8")

nomi_html = open("pokemon_nomi.html", "w", encoding="utf-8")


nomi_html.write("<html>\n")
nomi_html.write("<head>\n")
nomi_html.write("<title>Elenco Pokemon</title>\n")
nomi_html.write("</head>\n")
nomi_html.write("<body>\n") 

nomi_html.write("<h1>Elenco Pokemon</h1>\n")

for riga in file_nomi:
    nome = riga.strip()
    nomi_html.write(f"<p><a href='https://www.google.com/search?q={nome}' target='_blank'>{nome}</a></p>\n")

nomi_html.write("</body>\n")
nomi_html.write("</html>\n")    

nomi_html.close()