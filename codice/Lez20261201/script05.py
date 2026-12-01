# valori casuali

import random

for i in range(10):
    x = random.randint(1, 91)
    print(x)

mosse = ["sasso", "carta", "forbice"]


for i in range(10):
    mossa = random.choice(mosse)

    print(f"La mossa scelta è: {mossa}")
