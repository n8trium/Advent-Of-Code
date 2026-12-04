with open("input.txt") as fp:
    robot = fp.readlines()

robot=robot[0]

values = {
    'r' : 6,
    'o' : 1,
    'y' : 2,
    'g' : 3,
    'b' : 4,
    'v' : 5,
}

dist = values[robot[0]]
print(dist)
for i in range(len(robot)-1):
    j = robot[i]
    k = robot[i+1]
    diff = values[k]-values[j]
    if diff <= 0:
        diff +=6
    print(diff)
    dist += diff

print(dist)