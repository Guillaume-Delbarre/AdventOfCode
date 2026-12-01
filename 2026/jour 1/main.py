from math import prod

# Exercice 1
data = open("2026/jour 1/input.txt", "r").read().split("\n")
data = sorted([int(d) for d in data])

maxs = {}
for el in data :
    if el in maxs :
        maxs[el] += 1
    else :
        maxs[el] = 1


top3 = [k for k, v in sorted(maxs.items(), key=lambda x: x[1], reverse=False)[:3]]

print(top3)
print(prod(top3))