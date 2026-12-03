# Exercice 1
data = open("2026/jour 3/input.txt", "r").read().split("\n")
print("\n".join(data))
data = [[el for el in line] for line in data]


tot=0
for y in range(len(data)) :
    for x in range(len(data[y])) :
        if data[y][x] == "#" :
            # Vérification si on a un carré (juste besoin d'en trouver un autre dans la colonne et ligne)
            for dy in range(y+1, len(data)) :
                #print(f"Test pour y:{y},x:{x} et dy:{dy}")
                # print(f"Valeurs des cases : {data[dy][x]}, {data[dy][x+(dy-y)]}, {data[y][x+(dy-y)]}")
                if data[dy][x] == "#" and x+(dy-y)<len(data[y]) and data[dy][x+(dy-y)] == "#" and data[y][x+(dy-y)] == "#" :
                    #print("+1")
                    tot += 1

print(tot)


# Exercice 1
data = open("2026/jour 3/input.txt", "r").read().split("\n")
print("\n".join(data))
data = [[el for el in line] for line in data]


tot=0
for y in range(len(data)) :
    for x in range(len(data[y])) :
        if data[y][x] == "#" :
            # Vérification si on a un carré
            for y1 in range(y, len(data)) :
                for x1 in range(x+1, len(data[y])) :
                    # Les 4 points sont : x,y / x+dx,y+dy / x+dx-dy,y+dy+dx / x-dy
                    dx=x1-x
                    dy=y1-y
                    if data[y1][x1] == "#" and (x1!=x or y1!=y) :
                        if y+dx < len(data) and x-dy >= 0 and y1+dx < len(data) and x1-dy >= 0 :
                            if data[y+dx][x-dy] == "#" and data[y1+dx][x1-dy] == "#" :
                                # print(f"On a la validation avec {y},{x},  {y1}, {x1},  {y+dx}, {x-dy},  {y1+dx}, {x1-dy}")
                                tot += 1

print(tot)