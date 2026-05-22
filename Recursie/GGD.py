def GGD(a,b):
    if b == 0:
        return a
    return GGD(b, a%b)

print(GGD(25,1005))