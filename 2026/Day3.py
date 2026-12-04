from pathlib import Path

file_path = Path(__file__).parent / "Day3_input.txt"
with open(file_path, "r") as file:
    grounds = [str(line.strip()) for line in file]

"Part one"
X_LEN = len(grounds)
Y_LEN = len(grounds[0])
print(X_LEN,Y_LEN)
total = 0
for x in range(1,X_LEN+1):
    Ks = []
    for i in range(x):
        if grounds[X_LEN-x+i][i] == "#":
            Ks.append(i)
    for j in Ks:
        for k in Ks:
            if j != k and grounds[X_LEN-x+j][k] == '#' and grounds[X_LEN-x+k][j] == '#':
                total += 1

for y in range(1,Y_LEN):
    Ks = []
    for i in range(y):
        if grounds[i][Y_LEN-y+i] == "#":
            Ks.append(i)
    for j in Ks:
        for k in Ks:
            if j != k and grounds[j][Y_LEN-y+k] == '#' and grounds[k][Y_LEN-y+j] == '#':
                total += 1
total = int(total/2)
print(total)

"Part two"
#Test: answer = 196
grounds = [
"#######",
"#######",
"#######",
"#######",
"#######",
"#######",
"#######"]
X_LEN = len(grounds)
Y_LEN = len(grounds[0])

def skew (grid, xs, ys):
    new_grid = []
    for y in range(Y_LEN):
        nline = grid[y][:-xs] + grid[y][-xs:]
        new_grid.append(nline)
    return new_grid

print(X_LEN,Y_LEN)
total = 0
for x in range(1,X_LEN+1):
    Ks = []
    for i in range(x):
        if grounds[X_LEN-x+i][i] == "#":
            Ks.append(i)
    for j in Ks:
        for k in Ks:
            if j != k and grounds[X_LEN-x+j][k] == '#' and grounds[X_LEN-x+k][j] == '#':
                total += 1

for y in range(1,Y_LEN):
    Ks = []
    for i in range(y):
        if grounds[i][Y_LEN-y+i] == "#":
            Ks.append(i)
    for j in Ks:
        for k in Ks:
            if j != k and grounds[j][Y_LEN-y+k] == '#' and grounds[k][Y_LEN-y+j] == '#':
                total += 1
total = int(total/2)
print(total)
