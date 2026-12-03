# Apertura file
fhandle=open("D:\\repository\\Python\\Python-for-everybody-excercises\\Chapter-9\\exercise-1-text.txt")

# Dizionari e Liste
dFile = dict()
lRowFile = []
lWordsFile = []

for rowFile in fhandle:
    lRowFile=rowFile.split()
    print(lRowFile)

    for idxWords in range(len(lRowFile)):
        lWordsFile = lRowFile[idxWords]
        if lWordsFile.strip() not in dFile:
            dFile[lWordsFile.strip()] = lWordsFile.strip()

print(dFile)

# Chiusura file
fhandle.close()
