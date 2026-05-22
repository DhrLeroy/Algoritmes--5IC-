def quicksort(lijst):
    lengte = len(lijst)

    if lengte <= 1:
        return lijst

    midden = lengte//2

    middelste_waarde = lijst[midden]

    kleiner = []
    gelijk = []
    groter = []

    # C# = foreach(var getal in lijst)
    for waarde in lijst:
        if waarde < middelste_waarde:
            # C#: kleiner.Add(waarde);
            kleiner.append(waarde)
        elif waarde > middelste_waarde:
            groter.append(waarde)
        else:
            gelijk.append(waarde)
    
    gesorteerd = []
    kleiner_gesorteerd = quicksort(kleiner)
    groter_gesorteerd = quicksort(groter)
    gesorteerd.extend(kleiner_gesorteerd)
    gesorteerd.extend(gelijk)
    gesorteerd.extend(groter_gesorteerd)

    return gesorteerd



getallen = [19,7,15,12,16,18,4,11,13]
print(quicksort(getallen))