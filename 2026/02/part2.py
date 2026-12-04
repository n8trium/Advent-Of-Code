with open("input.txt") as fp:
    robot = fp.readlines()

robot=robot[0]

counts = {}
l = len(robot)
unique=0
for i in robot:
    if i in counts:
        counts[i]+=1
    else:
        counts[i]=1
        unique+=1
print(counts)

values = {
    'r' : 6,
    'o' : 1,
    'y' : 2,
    'g' : 3,
    'b' : 4,
    'v' : 5,
}

ideal_order = 'rvbgyo'
dist=6*(len(robot)-unique)
first = True

for i in range(len(ideal_order)):
    if ideal_order[i] in counts:
        if first:
            dist+=values[ideal_order[i]]
            first = False
        for j in range(len(ideal_order)):
            if j > i:
                if ideal_order[j] in counts:
                    print(ideal_order[i],ideal_order[j])
                    diff = values[ideal_order[j]] - values[ideal_order[i]]
                    if diff <= 0:
                        diff += 6
                    dist += diff
                    break
print(dist)