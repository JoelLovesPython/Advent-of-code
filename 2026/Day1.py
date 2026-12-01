from pathlib import Path
from functools import reduce
file_path = Path(__file__).parent / "Day1_input.txt"
with open(file_path, "r") as file:
    IDs = [int(num.strip()) for num in file]

"Part one"
# first brute force thought:

Nums = {}
for i in IDs:
    if i in Nums.keys():
        Nums[i] += 1
    else:
        Nums[i] = 1
x = 1
for v, i in Nums.items():
    if i >= 6:
        x = x*v
        #print(v, i)
#print(x)

"Part two"
x = 1
for v, i in Nums.items():
    if i <= 2:
        x = x*v
        print(v, i)
print(x)