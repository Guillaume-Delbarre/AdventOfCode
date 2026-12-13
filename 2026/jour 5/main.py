# Exercice 1
data = open("2026/jour 5/input.txt", "r").read().split("\n")[0].split(" ")
print(data)

def get_value(start:str, button):
    #print(f"get_value : start:{start}  /  button:{button}")
    if button == "[bksp]" :
        if len(start) == 1 :
            return "0"
        else :
            return start[:-1]
    elif button == "[oct]" :
        return str(oct(int(start)))[2:]
    elif button[1] == "*" :
        return str(int(start)*int(button[2]))
    elif button[1] == "/" :
        return str(int(start)//int(button[2]))
    elif button[2] == "-" :
        return start.replace(button[1], button[4])
    else :
        return str(int(start+button[1]))

results = set()
results.add("0")

old = len(results)
new = 0
while old != new :
    old=new
    to_add = set()
    for value in results :
        for b in data:
            val = get_value(value, b)
            if len(val) <= 4 and val not in results :
                to_add.add(val)
    results = results.union(to_add)
    new=len(results)

print(sum([int(v) for v in results]))