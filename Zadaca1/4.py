import random

brojevi = random.sample(range(0,1000),50)
brojac = 0
rijecnik = {}
i = 0

while i < 10:
    for x in brojevi:
        broj = int(x)
        while broj > 0:
            pom = broj % 10
            if pom == i:
                brojac += 1
                rijecnik[i] = brojac
            broj = int(broj/10)
    brojac = 0
    i += 1
    
print(brojevi)
print(rijecnik)