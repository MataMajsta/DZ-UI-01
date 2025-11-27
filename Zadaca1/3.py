import random

def loto642():
    i = 0
    brojevi = []
    while i < 7:
        broj = random.randint(0,42)
        if broj not in brojevi:
            brojevi.append(broj)
            i += 1
    return brojevi

korisnik=[5,20,14,22,35,40]

loto = loto642()

tocni=[]
sum=0
print(f"Bonus broj je broj: {loto[6]}")
loto.pop()

for x in korisnik:
    for y in loto:
        if x == y:
            tocni.append(x)
            sum += x
            
print(f"Izvučeni brojevi su {loto}")

if tocni == []:
    print("Nemate točnih pogodaka!")
else:
    print(f"Pogođeni brojevi: {tocni}")
    print(f"Zbroj pogođenih brojeva: {sum}")
    print(f"Najveći pogođeni broj: {max(tocni)}")
    print(f"Najmanji pogođeni broj: {min(tocni)}")