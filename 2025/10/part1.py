import itertools
total=0

def recursor(g, l, list_of_buttons, max_val=0):
    while True:
        max_val+=1
        print
        perms = list(itertools.combinations(list_of_buttons, r=max_val))
        for push_order in perms:
            nl=l.copy()
            for each_push in push_order:
                nl=push_button(nl, each_push)
            if nl == g:
                return max_val

def push_button(lights, toggles):
    if type(toggles) is int:
        if lights[toggles] == 0:
            lights[toggles] = 1
        elif lights[toggles] == 1:
            lights[toggles] = 0
        return(lights)
    for val in toggles:
        if lights[val] == 0:
            lights[val] = 1
        elif lights[val] == 1:
            lights[val] = 0
    return(lights)
        

with open("input.txt") as fp:
    for line in fp:
        first, *raw_buttons, raw_joltage = line.rstrip().split()
        indicator=[0] * len(first[1:-1])
        starting_position=indicator
        goal=[]
        for _ in first[1:-1]:
            if _=='.':
                goal.append(0)
            else:
                goal.append(1)
        buttons = list(map(eval, raw_buttons))
        max_toggles = recursor(goal, indicator, buttons)
        #print(max_toggles)
        total+=max_toggles
print(f"\nTotal: {total}")