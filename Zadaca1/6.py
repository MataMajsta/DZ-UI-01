def provjera(a,b,r,x1,x2):
    x = float(x1)
    y = float(x2)
    if (x-float(a))**2 + (y-float(b))**2 == r**2:
        print("Unesena točka se nalazi na kružnici")
        return 1
    else:
        print("Unesena točka se ne nalazi na kružnici")
        return 0

a = b = i = 0
r = 5
tocni = 0

print("Unesite 10 točaka (format 'x,y')")
while i < 10:
    unos=input()
    rez=unos.split(',')
    if rez[0]=='0' and rez[1]=='0':
        break
    tocni += provjera(a,b,r,rez[0],rez[1])
    i += 1

print(f"Pogođeno je {tocni/i * 100}% točaka")