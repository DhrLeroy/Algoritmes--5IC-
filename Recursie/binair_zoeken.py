def binair_zoeken(lijst, getal, extra):
    lengte = len(lijst)
    if lengte == 0:
        return -1
    midden = lengte//2
    middelste_waarde = lijst[midden]

    if middelste_waarde == getal:
        return midden + extra
    elif getal > middelste_waarde:
        tweede_deel = lijst[midden:]
        return binair_zoeken(tweede_deel, getal, midden+extra)
    else:
        eerste_deel = lijst[:midden]
        return binair_zoeken(eerste_deel,getal,extra)


getallen = [1, 2, 3, 6, 8, 12, 15, 18, 23, 29, 91, 183, 199, 209, 281, 365,10000]
''' invoer
C#:

    Console.Write("Getal :");
    var getal = Convert.ToInt32(Console.ReadLine());

'''
getal = int(input("Getal: "))
plaats_getal = binair_zoeken(getallen, getal,0)
print(plaats_getal)