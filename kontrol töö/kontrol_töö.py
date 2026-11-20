print("Ruutvõrrandi lahendamine")
a=float(input("Sisesta a => "))
b=float(input("Sisesta b => "))
c=float(input("Sisesta c => "))
D=b*b-4*a*c
if D>0:
    x1=(-b+D**0.5)/(2*a)
    x2=(-b-D**0.5)/(2*a)
    print("Kaks lahendit:", x1, x2)
elif D==0:
    x=-b/(2*a)
    print("Üks lahend:", x)
else:
    print("Reaalarvulised lahendid puuduvad")
print("Palga arvutamine")
tunnid=float(input("Sisesta töötunnid nädalas => "))
tunnitasu=float(input("Sisesta tunnitasu (€) => "))
if tunnid<0 or tunnid>168:
    print("Vigane tundide arv")
elif tunnid<=40:
    palk=tunnid*tunnitasu
    print("Nädalapalk:", palk, "€")
else:
    palk=40*tunnitasu+(tunnid-40)*tunnitasu*1.5
    print("Nädalapalk koos ületundidega:", palk, "€")
print()
print("Parkimise hind")
tunnid=int(input("Sisesta parkimise aeg tundides => "))
if tunnid<=0:
    print("Vigane aeg")
elif tunnid>=8:
    print("Hind: 10 € (päevapilet)")
elif tunnid>=3:
    print("Hind: 5 €")
else:
    print("Hind: 2 €")