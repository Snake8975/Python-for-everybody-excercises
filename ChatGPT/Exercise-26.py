import sys

# funzioni
def stampaMagazzino(dMag):
    for rowFile in dMag:        
        print(f"{rowFile}: {dMag[rowFile]} ")


# Dizionari e Liste
magazzino = {
    "Monitor": 12,
    "Tastiera": 25,
    "Mouse": 40,
    "Notebook": 8,
    "Stampante": 5
}

# Stampa delle scorte iniziali
print("========== MAGAZZINO ==========\n")
stampaMagazzino(magazzino)

# Movimentazione di magazzino
# Prodotto
while True:
    vProdotto = input("Inserisce il prodotto da movimentare: ")
    if vProdotto is None or vProdotto == "":
        print("E' obbligatorio inserire un codice articolo.")
        continue

    vProdotto=vProdotto.strip().title()
    break

# Tipo movimento
while True:
    vTipoMovimento = input("Inserisce il tipo di movimento (C=Carico, S=Scarico): ")
    if vTipoMovimento is None or vTipoMovimento == "":
        print("E' obbligatorio inserire un tipo di movimento.")
        continue

    vTipoMovimento = vTipoMovimento.strip().upper()
    if vTipoMovimento != "C" and vTipoMovimento != "S":
        print("I movimenti possono essere solo di carico (C) o scarico (S).")
        continue

    break
print("")
# Quantità da movimentare
while True:
    vQtaMovimento = input("Inserisce la quantità da movimentare: ")
    try:
        vQtaMovimento = int(vQtaMovimento)
    except ValueError:
        print("Il valore inserito non è un numero.")
        continue

    if vQtaMovimento <= 0:
        print("Non è possibile inserire un valore minore o uguale a zero.")
        continue

    break
print(f"\nProdotto: {vProdotto}")
print(f"Movimento (C/S): {vTipoMovimento}")
print(f"Quantità: {vQtaMovimento}")

# Gestione movimento    
if vProdotto in magazzino:
    if vTipoMovimento == "C":
        magazzino[vProdotto] += vQtaMovimento
    else:
        if vQtaMovimento > magazzino[vProdotto]:
            print("Non è possibile scaricare una quantità maggiore di quella presente a magazzino.")
            print("\nMovimento rifiutato")
            exit()
        else:
            magazzino[vProdotto] -= vQtaMovimento
else:
    if vTipoMovimento == "C":
        magazzino[vProdotto] = vQtaMovimento
    else:
        print("Non è possibile eseguire un movimento di scarico se l'articolo non è a magazzino.")
        print("\nMovimento rifiutato")
        exit()

if vTipoMovimento=="C":
    print("\nCarico effettuato")
else:
    print("\nScarico effettuato")


print("\n========== RIEPILOGO ==========\n")
stampaMagazzino(magazzino)
