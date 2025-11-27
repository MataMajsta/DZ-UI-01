dnevnik = {"ivan":(3,2,4),"marko":(5,5,4),"ana":(2,3,4)}
novi = {}
rjesenje = {}
broj = []
studenti = []

for (k,v) in dnevnik.items():
    novi[k] = round(sum(v)/len(v))

for (k,v) in novi.items():
    if v not in broj:
        broj.append(v)
        
for i in broj:
    for (k,v) in novi.items():
        if v == i:
            studenti.append(k)
    rjesenje[i] = sorted(studenti)
    studenti = []

print(rjesenje)