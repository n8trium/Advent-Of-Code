import itertools
total = 0

def recursor(g, l, list_of_buttons, max_val=0):
    while True:
        max_val+=1
        perms = list(itertools.combinations_with_replacement(list_of_buttons, r=max_val))
        print(max_val, len(perms))
        for push_order in perms:
            nl=l.copy()
            for each_push in push_order:
                if type(each_push) == int:
                    nl[each_push]+=1
                else:
                    for button in each_push:
                        nl[button]+=1
                if max(nl) > max(g):
                    break
            if nl == g:
                return max_val

with open("input.txt") as fp:
    for line in fp:
        first, *raw_buttons, raw_joltage = line.rstrip().split()
        buttons = list(map(eval, raw_buttons))
        joltage=list(map(int, raw_joltage[1:-1].split(',')))
        curr_jolt=[0]*len(joltage)
        max_toggles = recursor(joltage, curr_jolt, buttons, max(joltage)-1)
        print(max_toggles)
        total+=max_toggles
print(f"\nTotal: {total}")
