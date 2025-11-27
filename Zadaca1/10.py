niz = ["aba","abc","cc","ijiki"]
brojac = 0

for rijec in niz:
    if rijec.count(rijec[0]) and len(rijec) >= 3:
        brojac += 1
        
print(brojac)