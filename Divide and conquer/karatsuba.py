def karatsuba(x,y):
    if x < 10 or y < 10:
        return x*y

    lengte_x = len(str(x))
    lengte_y = len(str(y))
    lengte = min(lengte_x, lengte_y)
    a = int(str(x)[:lengte//2])
    b = int(str(x)[lengte//2:])
    c = int(str(y)[:lengte//2])
    d = int(str(y)[lengte//2:])

    #a,b = divmod(x,10*(len(str(x))//2))

    z0 = karatsuba(b,d)
    z1 = karatsuba(a,c)
    z2 = karatsuba((a+b),(c+d))

    return (z1 * 10**(lengte*2)) + ((z2-z1-z0)*10**lengte) + z0

x = 1234
y = 5678
print(x*y)
print(karatsuba(x,y))