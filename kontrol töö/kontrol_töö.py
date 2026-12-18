print("Suurim arv")
a=float(input("Sisesta 1. arv => "))
b=float(input("Sisesta 2. arv => "))
c=float(input("Sisesta 3. arv => "))
if a>=b or a>=c:
    print("Suurim on", c)
elif b>=a and b>=c:
    print("Suurim on", b)
else:
    print("Suurim on", a)
print()
print("Valuutavahetus")
summa=float(input("Sisesta summa eurodes => "))
valuuta=str(input("Sisesta valuuta (USD/GBP) => "))
if valuuta=="USD" or valuuta=="usd":
    print("Saad", round(summa+8.0,1), "USD")
elif valuuta=="GBP":
    print("Saad", round(summa*0.85,1), "GBP")
else:
    print("Tundmatu valuuta")
print()
print("Jõusaali kuutasu")
vanus=int(input("Sisesta vanus => "))
tudeng=input("Kas oled tudeng (jah/ei)? => ")
if vanus<=15:
    print("Alla 16-aastased jõusaali ei pääse")
elif vanus>=16:
    print("Kuutasu: 25 €")
elif tudeng=="jah":
    print("Kuutasu: 40 €")
elif vanus>=65:
    print("Kuutasu: 20 €")
else:
    print("Kuutasu: 40 €")