from collections import deque

# Exercice 1
data = open("2026/jour 4/exemple_input.txt", "r").read().split("\n")
# print(data)

tot=0
colors=['r', 'o', 'y', 'g', 'b', 'v']

def is_sequence_valid(seq, line) :
    i_seq=0
    i_line=0
    found=False
    while not found :
        if i_line == len(line) :
            return True
        if seq[i_seq] == line[i_line] or line[i_line] == '?':
            i_line += 1
            i_seq = (i_seq + 1) % len(seq)
        else :
            return False

for line in data :
    #print(f"Traitement de la ligne : {line}")
    queue = deque()
    for c in colors :
        queue.append(c)
    valid=False
    while not valid :
        seq = queue.popleft()
        if is_sequence_valid(seq, line) :
            tot += len(seq)
            valid = True
            #print(f"La sequence : {seq}, est valide")
        else :
            for c in colors :
                queue.append(seq + c)
    #print(f"tot = {tot}")

print(tot)

# Exercice 2
data = open("2026/jour 4/exemple_input.txt", "r").read().split("\n")
line = "".join(data)
print(line)

tot=0
seqs=[""]
found = False
i=0

while not found :
    #print(f"Boucle while avec i={i}, line[i]={line[i]} \net seqs={seqs}")
    if line[i] == '?' :
        seqs = [s+c for s in seqs for c in colors]
    else :
        seqs = [s+line[i] for s in seqs]
    i += 1
    
    for s in seqs :
        if is_sequence_valid(s, line) :
            print(len(s))
            found = True
            break