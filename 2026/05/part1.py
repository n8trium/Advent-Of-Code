import itertools

with open("input.txt") as fp:
    buttons = fp.read().split()
buttons = [a[1:-1] for a in buttons]

nums = set()

def push_button(button, val=0):
    if button.isdigit():
        return int(str(val)+str(button))
    if button[0] == '*':
        return val*int(button[1:])
    if button[0] == '/':
        return val//int(button[1:])
    if '->' in button:
        n, m = button.split('->')
        return int(str(val).replace(n, m))
    if button == 'oct':
        return int(oct(val)[2:])
    if button == 'bksp':
        if len(str(val)) < 2:
            return 0
        return int(str(val)[:-1])
    


for i in list(itertools.product(buttons, buttons, buttons)):
    display = 0
    for j in i:
        display = push_button(j, display)
        nums.add(display)
#print(sorted(nums))
print(sum(nums))