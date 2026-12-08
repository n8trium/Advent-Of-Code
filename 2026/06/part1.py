lights = {}
all_lights=set()
with open("input.txt") as fp:
    for line in fp.read().split():
        a, *b = line.split('-')
        all_lights.add(int(a))
        [all_lights.add(val) for val in list(map(int, b[0].split(',')))]
        lights[int(a)] = set(map(int, b[0].split(',')))

for i in all_lights:
    if i not in lights:
        lights[i]=set()
        continue
    for j in lights[i]:
        if j not in lights:
            lights[j]={i}
            continue
        lights[j].add(i)

corners = [i for i in lights if len(lights[i]) == 2]
dist_c1 = {corners[0] : 0}

dist=0
check_next = list(lights[corners[0]])
while True:
    check_these = set(check_next)
    check_next = []
    dist+=1
    for i in check_these:
        if i in dist_c1:
            continue
        dist_c1[i] = dist
        check_next.extend([_ for _ in lights[i]])
    if all(corner in dist_c1 for corner in corners):
        break
curr_smaller = (-1, -1)
for corner in corners:
    if dist_c1[corner] == 0:
        continue
    if curr_smaller == (-1, -1):
        curr_smaller = (corner, dist_c1[corner])
    elif curr_smaller[1] > dist_c1[corner]:
        curr_smaller = (corner, dist_c1[corner])
c2 = curr_smaller[0]
dist=0
dist_c2 = {c2 : 0}
check_next = list(lights[c2])
while True:
    check_these = set(check_next)
    check_next = []
    dist+=1
    for i in check_these:
        if i in dist_c2:
            continue
        dist_c2[i] = dist
        check_next.extend([_ for _ in lights[i]])
    if all(corner in dist_c2 for corner in corners):
        break
proper = max(dist_c2.values())//2
for i in all_lights:
    if dist_c1[i] != proper:
        continue
    elif dist_c2[i] != proper:
        continue
    print(i)
    break