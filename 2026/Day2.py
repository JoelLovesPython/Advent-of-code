from pathlib import Path

file_path = Path(__file__).parent / "Day2_input.txt"
program = str(file_path.read_text(encoding = "utf-8"))

"Part one"
# ...roygbvroygbvr...
cols = "roygbv"
l = 'r' #last colour
tot = 0
for c in program:
    tot += (6 + cols.find(c) - cols.find(l))%6
    if c == l:
        tot += 6
    l = c
print(tot)

"Part two"
print(6*len(program)-5)