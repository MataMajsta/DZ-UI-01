matrica = [["5","4","a","1"],["c","3","12","b"],["7","9","0","d"]]
rjecnik = {}
i = j = 0

for red in matrica:
    for znak in red:
        if znak.isnumeric() == False:
            rjecnik[(i,j)] = znak
        j += 1
    i+=1
    j=0
    
print(rjecnik)