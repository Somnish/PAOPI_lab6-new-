pos = input("Введть індекс шахової" 
" клітинки для тури: ").strip()

cols = {'a':1,'b':2,'c':3,'d':4,'e':5,'f':6,'g':7,'h':8}

col = cols[pos[0]]
row = int(pos[1])

attack = set()

for i in range(1, 9):
    if i != row:
        attack.add((i, col))
    if i != col:
        attack.add((row, i))

for r in range(8, 0, -1):
    line = ""
    for c in range(1, 9):
        if (r, c) == (row, col):
            line += "R  "
        elif (r, c) in attack:
            line += "*  "
        else:
            line += ".  "
    print(line.rstrip())
