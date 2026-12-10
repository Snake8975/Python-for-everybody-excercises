# Apertura file
#fhandle=open("D:\\repository\\Python\\Python-for-everybody-excercises\\Chapter-9\\exercise-2-text.txt")
fhandle=open("C:\\repository\\mailward-sample.mbox")

# Dizionari e Liste
lDays=['mon', 'tue', 'wed', 'thu', 'fri', 'sat', 'sun']
dDays = dict()
lRowFile = []

for rowFile in fhandle:
    if 'From ' in rowFile:
        lRowFile=rowFile.split()
        for vWord in lRowFile:
            if '@' in vWord.strip().lower():
                if vWord not in dDays:
                    dDays[vWord] = 1
                else:
                    dDays[vWord] += 1
            
print(dDays)

vMax = None

for vDiz in dDays:
    if vMax is None or dDays[vDiz] > vMax:
        vUserMax = vDiz
        vMax =dDays[vDiz]

print(f"L'indirizzo {vUserMax} è stato trovato il numero massimo di volte {vMax}")

# Chiusura file
fhandle.close()