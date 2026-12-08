from collections import deque

with open("input.txt") as fp:
    buttons = [a.strip('[]') for a in fp.read().split()]

nums = set([0])

def push_button(button, val=0):
    if button.isdigit():
        val = int(str(val)+str(button))
    if button[0] == '*':
        val *= int(button[1:])
    if button[0] == '/':
        val //= int(button[1:])
    if '->' in button:
        n, m = button.split('->')
        val = int(str(val).replace(n, m))
    if button == 'oct':
        val = int(oct(val)[2:])
    if button == 'bksp':
        if len(str(val)) < 2:
            return 0
        val = int(str(val)[:-1])
    return val if len(str(val)) <= 4 else 0
queue = deque(nums)
while queue:
    display = queue.pop()
    for button in buttons:
        new_display = push_button(button, display)
        if new_display not in nums:
            queue.append(new_display)
            nums.add(new_display)
#print(sorted(nums))
print(sum(nums))