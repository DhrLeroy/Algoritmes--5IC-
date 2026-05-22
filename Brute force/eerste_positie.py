letters = ["C", "A", "B", "D", "B", "U" ]

letter = input("Letter: ")
positie = -1

for i in range(len(letters)):
    if letter == letters[i]:
        positie = i
        break
    #print(f'{i}: {letters[i]}')
print(f'Eerste positie van {letter} is {positie}')