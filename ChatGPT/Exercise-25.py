# Librerie
import sys
import os

# PARTE A: Importazione degli ordini
while True:
    varFileName=input("Inserisci il nome del file da importare: ")
    varFileName = varFileName.strip()
    if varFileName.lower()=='exit':
        exit()
    try:
        fhandle=open(varFileName,"r")
    except FileNotFoundError:
        print("Errore: file inesistente, inserisci nuovamente il percorso.") 
        continue

    break

# Esco per file vuoto
if os.stat(varFileName).st_size==0:
    print("File vuoto")
    exit()

# PARTE B: Elaborazione e statistiche
# Inizializzazione delle Liste
tOrdini=[]
tRiga_Ordine=[]
tOrdini_Importanti = []
tClienti_Importanti = []
vCount_Ordini = 0
vCount_Ordini_Confermati = 0 
vCount_Ordini_Annullati  = 0
vCount_Ordini_In_Attesa  = 0
vFatturato_Ordini_Confermati=0
vOrdine_Max = None

# Ciclo file
for righe in fhandle:
    tOrdini.append(righe)
    tRiga_Ordine=righe.split(";")

    # Operazioni
    vCount_Ordini += 1

    # conversione quantità e valore
    try:
        vQta_Riga_Ordine=int(tRiga_Ordine[4])
    except ValueError:
        print(f"Errore: nella riga {vCount_Ordini}: dato importato del quantità errato") 
        continue

    try:
        vPrz_Riga_Ordine=float(tRiga_Ordine[5])
    except ValueError:
        print(f"Errore: nella riga {vCount_Ordini}: dato importato del prezzo errato") 
        continue
    
    vOrdine_Fatturato = vQta_Riga_Ordine * vPrz_Riga_Ordine

    # Elaborazione stati ordine
    if tRiga_Ordine[6].strip().upper() == 'CONFERMATO':
            vCount_Ordini_Confermati += 1
            vFatturato_Ordini_Confermati = vFatturato_Ordini_Confermati + vOrdine_Fatturato

            # Ordine massimo
            if vOrdine_Max is None or vOrdine_Fatturato > vOrdine_Max:
                vOrdine_Max = vOrdine_Fatturato
                vOrdine_Max_Cliente = tRiga_Ordine[2]
                vOrdine_Max_Num_Ordine = tRiga_Ordine[0]

            # PARTE C: Clienti e ordini importanti
            if vOrdine_Fatturato > 1000:
                vCliente = tRiga_Ordine[2].strip()
                vOrdine = tRiga_Ordine[0].strip()

                if vCliente not in tClienti_Importanti:
                    tClienti_Importanti.append(vCliente)

                tOrdini_Importanti.append(vOrdine)
                
    elif tRiga_Ordine[6].strip().upper() == 'ANNULLATO':
        vCount_Ordini_Annullati +=1
    elif tRiga_Ordine[6].strip().upper() == 'IN_ATTESA':
        vCount_Ordini_In_Attesa  += 1
    else:
        continue


# Stampa del report
print("\n========== SALES DATA ANALYZER ==========")
print(f"\nOrdini totali: {vCount_Ordini}")
print(f"Ordini confermati: {vCount_Ordini_Confermati}")
print(f"Ordini annullati: {vCount_Ordini_Annullati}")
print(f"Ordini in attesa: {vCount_Ordini_In_Attesa}")
print(f"\nFatturato confermato: {vFatturato_Ordini_Confermati}")
if vCount_Ordini_Confermati > 0:
    print(f"Media ordini confermati: {round((vFatturato_Ordini_Confermati/vCount_Ordini_Confermati),2)}")

if vOrdine_Max is not None:
    print("\n--- ORDINE CONFERMATO PIÙ COSTOSO ---")
    print(f"Codice: {vOrdine_Max_Num_Ordine}")
    print(f"Cliente: {vOrdine_Max_Cliente}")
    print(f"Valore: {vOrdine_Max}")

print("\n--- ORDINI IMPORTANTI ---")
print("\nClienti")
print(tClienti_Importanti)
print("\nOrdini")
print(tOrdini_Importanti)


# PARTE D: Ricerca del cliente
while True:
    varUser=input("\nInserisci il cliente che vuoi ricercare: ")
    varUser = varUser.strip()
    if varUser =='':
        print("Errore: devi inserire il cliente")
        continue
    break

varCount = 0
for righe in tOrdini:
    varRow = righe
    tRiga_Ordine=righe.split(";")
    if varUser.lower() == tRiga_Ordine[2].lower().strip():
            # conversione quantità e valore
  
        try:
            vQta_Riga_Ordine=int(tRiga_Ordine[4])
        except ValueError:
            print(f"Errore: nella riga {vCount_Ordini}: dato importato del quantità errato") 
            continue

        try:
            vPrz_Riga_Ordine=float(tRiga_Ordine[5])
        except ValueError:
            print(f"Errore: nella riga {vCount_Ordini}: dato importato del prezzo errato") 
            continue

        vOrdine_Fatturato = vQta_Riga_Ordine * vPrz_Riga_Ordine
        print(f"{tRiga_Ordine[0]} - {tRiga_Ordine[3]} - {tRiga_Ordine[6]} - {round(vOrdine_Fatturato,2)}")
        varCount += 1

if varCount == 0:
    print("Non è stato trovato alcun ordine per il cliente inserito")
else:
    print(f"\nTotale ordini per il cliente {varUser}: {varCount}")


