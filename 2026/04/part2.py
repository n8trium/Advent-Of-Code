with open("input.txt") as fp:
    data = "".join(fp.read().splitlines())
for n in range(1, len(data)+1):
    pattern = ["?"]*n
    for m in range(len(data)):
        if data[m] == "?":
            continue
        l = m % n
        if pattern[l] == "?":
            pattern[l] = data[m]
        elif pattern[l] != data[m]:
            break
    else:
        print(len(pattern))
        break