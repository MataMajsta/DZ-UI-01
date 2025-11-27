def filter(pocetni,visina):
    krajnji={}
    for (r,v) in pocetni.items():
        if v > visina:
            krajnji[r] = v
    return krajnji

pocetni = {}
pocetni['Pero Peric'] = 175
pocetni['Marko Markic'] = 180
pocetni['Jure Juric'] = 165
pocetni['Marija Maric'] = 190

print(pocetni)
print("Unesi visinu po kojoj se filtrira")
visina = int(input())
krajnji = filter(pocetni,visina)

print(krajnji)