squares = set()
coords = set()
with open(f"input.txt") as fp:
    data = fp.read().splitlines()
for i in range(len(data)):
    for j in range(len(data[i])):
        if data[i][j] == '#':
            coords.add((j,i))
for i in coords:
    for j in coords:
        if j > i:
            n = j[0] - i[0]
            m = j[1] - i[1]
            k = (i[0]-m, i[1]+n)
            l = (i[0]+n-m, i[1]+m+n)
            if k not in coords:
                continue
            elif l not in coords:
                continue
            else:
                sq = tuple(sorted([i, j, k, l]))
                squares.add(sq)
print(len(squares))