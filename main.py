import random
import sys
import time
import os

os.system("cls" if os.name == "nt" else "clear")
print("\033[1mL'IMPOSTORE\033[0m\n")

# Persone e controllo numero giocatori
nump = input("Quante persone giocano? (tra 4 e 10):  ")

if nump.isdigit():
    nump = int(nump)
    if 4 <= nump <= 10:
        pass
    else:
        print("Il numero dei giocatori non è corretto")
        sys.exit()
else:
    print("Errore")
    sys.exit()

parole = [
    "Pizza","Biscotto","Rollerblade","Spider-man","Spiaggia","Ufficio","Scuola",
    "Cognata","Batman","Computer","Deserto","Polenta","Focaccia","Jesù","Diario",
    "Pavimento","Latte","Cane","Felpa","Zenzero","Obelisco","Dragon-Ball","Matematica",
    "Caraffa","Africa","Italia","Roma","Vaso","Basket","Sport","Waffle","Cavo","Pirati",
    "Telefono","Baffetto","Merendina","Camicia","Moto","Pantofola","Chiavi","Arcobaleno",
    "Hamburger","Occhi","Combattere","Robot","Stella","Cuscino","Leccalecca","Russia"
    ]

# Scelta parola
p = random.choice(parole)
partita = ["Impostore"]

for _ in range(nump - 1):
    partita.append(p)

# Ruoli
giocatori = []
gr = {}
for x in range(1, nump+1):
    g = input(f"Inserisci il nome del giocatore {x}:  ")
    giocatori.append(g)
    print(f"5s per la rivelazione del ruolo di {g}")
    print("")
    for i in range(5, 0, -1):
        print(f"0{i}")
        time.sleep(1)
    ruolo = random.choice(partita)
    partita.remove(ruolo)
    print(f"{g}: {ruolo}")
    gr[g] = ruolo
    print("Sparice in 3s")
    print("")
    for i in range(3, 0, -1):
        print(f"0{i}")
        time.sleep(1)
    os.system("cls" if os.name == "nt" else "clear")

# Tempo parole
tempo = int(len(giocatori) * 30)
for i in range(tempo, 0, -1):
    s = int(i % 60)
    m = int(i / 60) % 60
    print("Tempo per dire i termini correlati alla parola principale:")
    print(f"{m:02}:{s:02}")
    time.sleep(1)
    os.system("cls" if os.name == "nt" else "clear")

print("FINE!!")

# Momento votazioni
print("Basandosi sulla lista delle persone quì sotto scrivi il numero della persona che credi sia l'impostore")
for i, x in enumerate(giocatori):
    print(f"{i}: {x}", end=", " if i < len(giocatori) - 1 else "")

print("\n")

vp = {}
for k in giocatori:
    while True:
        v = input(f"{k} scrivi il numero della persona che credi sia l'impostore:  ")
        if v.isdigit() and 0 <= int(v) <= len(giocatori) - 1:
            vp[k] = int(v)
            break

# Conteggio voti
conteggio = [0] * len(giocatori)
for voto in vp.values():
    conteggio[voto] += 1

voto_max = max(conteggio)
migliori = [giocatori[i] for i, c in enumerate(conteggio) if c == voto_max]

if len(migliori) == 1:
    print("\nSecondo i voti l'impostore è", migliori[0])
else:
    print("\nSecondo i voti gli impostori sono", ", ".join(migliori))

print("Ruoli reali:\n", ", ".join(f"{k} è {v}" for k, v in gr.items()))
