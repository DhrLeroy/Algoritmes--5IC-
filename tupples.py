games = [
    ("GTA 6", 100, 9.5),
    ("God of War", 60.50, 8)
]

for titel,prijs,rating in games:
    prijs = 0
    print(f"{titel} ({rating}/10) kost {prijs} euro")

games[0][1] = 0

print(games)