from functools import reduce
Operations = "[*6] [1->9] [9] [3] [0->4] [oct] [bksp] [/3] [*5]"
Test = "[9] [*9] [/2] [1->9] [oct] [bksp]" # Answer: 4268
#Operations = Test

"Part one"
def apply(num, o):
    if not(o):
        return num
    if len(o) == 1:
        return num*10+int(o)
    match o[0]:
        case '*':
            return num*int(o[1])
        case '/':
            return num//int(o[1])
        case 'o':
            nnum = int(f"{num:o}")
            return nnum
        case 'b': 
            if (num//10) == 0:
                return 0
            return num//10
        case _:
            nnum = 0
            for c in str(num):
                if c == o[0]:
                    nnum = nnum*10 + int(o[3])
                else:
                    nnum = nnum*10 + int(c)
            return nnum


Os = Operations[1:-1].split('] [')
Os.append(False)
nums = []
for s in Os:
    for a in Os:
        for b in Os:
            num = reduce(apply, [0,s,a,b])
            if not(num in nums):
                nums.append(num)
print(sum(nums))

"Part two"
def Apply(num, o):
    nnum = apply(num, o)
    if nnum > 9999:
        return num
    return nnum
change = True
while change:
    change = False
    for n in nums:
        for o in Os:
            num = Apply(n, o)
            if not(num in nums):
                nums.append(num)
                change = True
print(sum(nums))