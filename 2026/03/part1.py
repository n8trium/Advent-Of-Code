squares = 0
coords=[]
with open(f"input.txt") as fp:
    data = fp.read().splitlines()
for i in range(len(data)):
    for j in range(len(data[i])):
        if data[i][j] == '#':
            coords.append((j,i))

for i in coords:
    for j in coords:
        if j > i and i[0]==j[0]:
            #print(i, j)
            d = abs(i[1]+i[0]-j[0]-j[1])
            if (i[0]+d, i[1]) not in coords:
                continue
            elif (i[0], i[1]+d) not in coords:
                continue
            elif (i[0]+d, i[1]+d) not in coords:
                continue
            else:
                squares+=1
print(squares)