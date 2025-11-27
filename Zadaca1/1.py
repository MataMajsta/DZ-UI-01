import random

a = []
obradjeni = []
i = 0

while i < 100:
    a.append(random.randint(0,30))
    i += 1

print(a)

for broj in a:
    if broj not in obradjeni:
        if a.count(broj) >= 3:
            print(broj)
        obradjeni.append(broj)