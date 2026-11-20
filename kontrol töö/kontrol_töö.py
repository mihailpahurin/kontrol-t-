print("Kolmnurga kontroll")
a=float(input("Sisesta 1. külje pikkus => "))
b=float(input("Sisesta 2. külje pikkus => "))
c=float(input("Sisesta 3. külje pikkus => "))
if a+b>c and a+c>b and b+c>a:
    print("Kolmnurk on olemas")
    if a==b==c:
        print("Kolmnurk on võrdkülgne")
    elif a==b and b==c:
        print("Kolmnurk on võrdhaarne")
    elif a==b:
        print("Kolmnurk on erikülgne")
else:
    print("Sellist kolmnurka ei ole olemas")
print()
print("Hinde arvutamine")
punktid=int(input("Sisesta punktide arv (0-100) => "))
if punktid<0 or punktid>100:
    print("Vigane punktide arv")
elif punktid>=90:
    print("Hinne: 5")
elif punktid>=75:
    print("Hinne: 4")
elif punktid>=50:
    print("Hinne: 3")
else:
    print("Hinne: 2")
print()
print("Pileti hind")
vanus=int(input("Sisesta oma vanus => "))
if vanus<7:
    print("Pilet on tasuta")
elif 7<=vanus<=18 or vanus>=65:
    print("Pileti hind on 3 €")
else:
    print("Pileti hind on 6 €")