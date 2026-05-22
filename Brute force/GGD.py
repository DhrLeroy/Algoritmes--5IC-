getal1 = int(input("Getal 1: "))
getal2 = int(input("Getal 2: "))

kleinste = min(getal1,getal2)

ggd = 1

for deler in range(kleinste,0,-1):
    if getal1 % deler == 0 and getal2 % deler == 0:
        ggd = deler
        break

print(f'GGD van {getal1} en {getal2} is {ggd}')