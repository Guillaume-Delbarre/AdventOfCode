# Exercice 1
data = open("2026/jour 2/input.txt", "r").read().split("\n")

program="roygbv"
dico = {"r":0, "o":1, "y":2, "g":3, "b":4, "v":5}

pos = (0, 0) # position, distance

for el in data[0] :
    target = dico[el]
    if pos[0] > target :
        pos = (target, pos[1] + len(program) - (pos[0]-target))
    elif pos[0] < target :
        pos = (target, pos[1] + target - pos[0])
    elif pos[0] == target :
        pos = (target, pos[1] + len(program))
print(pos)


# Exercice 2
data = open("2026/jour 2/input.txt", "r").read().split("\n")[0]

program="roygbv"
dico = {"r":0, "o":1, "y":2, "g":3, "b":4, "v":5}
pos = (0, 0) # position, distance
# get all infos
nb = {"r":0, "o":0, "y":0, "g":0, "b":0, "v":0}
tot = 0
for el in data :
    nb[el] += 1
    tot += 1

while tot > 0:
    print(f"Test avec pos:{pos}")
    for i in range(pos[0], pos[0]-6, -1) :
        el = program[i]
        # print(f"el:{el} / i:{i} / test:{i%6}")
        if nb[el] > 0 :
            nb[el] -= 1
            pos=(i%6, pos[1] + 6+i-pos[0])
            print(f"new_pos:{pos} / el:{el} / i:{i} / mod:{i%6}")
            break
    tot -= 1
print(pos)
