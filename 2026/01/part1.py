nums = {}
with open("input.txt") as fp:
    for line in fp:
        line = line.rstrip()
        if line in nums:
            nums[line]+=1
        else:
            nums[line]=1
sum = 1
topThree = sorted(nums.values())[-3:]
for i in nums:
    if nums[i] in topThree:
        print(i)
        sum*=int(i)
print(sum)