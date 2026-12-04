with open("input.txt") as fp:
    data = fp.read().splitlines()
instructions=0
for line in data:
    for n in range(1, len(line)+1):
        pattern = ["?"]*n
        for m in range(len(line)):
            if line[m] == "?":
                continue
            l = m % n
            if pattern[l] == "?":
                pattern[l] = line[m]
            elif pattern[l] != line[m]:
                break
        else:
            instructions += len(pattern)
            break
print(instructions)