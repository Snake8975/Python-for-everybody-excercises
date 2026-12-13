# Apertura file
fhandle=open("D:\\repository\\Python\\Python-for-everybody-excercises\\Chapter-9\\mailward-sample.mbox")

# Dizionari e Liste
lRowFile = []
dEmail = dict()
lEmail = []
vEmail = []

for rowFile in fhandle:
    if 'From ' in rowFile:
        lRowFile=rowFile.split()
        for vWord in lRowFile:
            if '@' in vWord.strip().lower():
                lEmail = vWord.split('@')
                vEmail='@'+lEmail[1].strip()

                if vEmail not in dEmail:
                    dEmail[vEmail] = 1
                else:
                    dEmail[vEmail] += 1
            
print(dEmail)

# Chiusura file
fhandle.close()