import json


capoluoghi = {
    "piemonte": "Torino",
    "liguria": "Genova",
    "lombardia": "Milano",
}

capoluoghi2 = dict(
    piemonte="Torino",
    liguria="Genova",
    lombardia="Milano")


json_capoluoghi = json.dumps(capoluoghi, indent=4)


print(capoluoghi)
print(json_capoluoghi)