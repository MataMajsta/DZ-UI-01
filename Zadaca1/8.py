print("Unesite neki string: ")
unos = input().split(' ')
rezultat = {}
slova = []
final = []

for rijec in unos:
    for slovo in rijec:
        if slovo not in slova:
            slova.append(slovo)
            
for slovo in slova:
    for rijec in unos:
        if slovo in rijec:
            final.append(rijec)
    rezultat[slovo] = final
    final = []
    
print(rezultat)