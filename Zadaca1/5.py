pocetak=[5,7]
print("Unesite smjer kretanja (koristiti SJIZ)")
unos=input().upper()

for l in unos:
    if l == "S":
        pocetak[1] += 3
    if l == "J":
        pocetak[1] -= 1
    if l == "I":
        pocetak[0] += 1
    if l == "Z":
        pocetak[0] -= 1
        
print(f"Konočna pozicija robota: {pocetak}")