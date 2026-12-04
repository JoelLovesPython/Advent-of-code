from pathlib import Path

file_path = Path(__file__).parent / "Day4_input.txt"
with open(file_path, "r") as file:
    BarCodes = [str(code.strip()) for code in file]

# test: Answer = 16
'''BarCodes = [
'rgbrgbrgbr', # 3
'?rv',        # 2
'o??v???y',   # 5
'??bg?v??',   # 4
'??b?????',   # 1
'???']        # 1'''
"Part one"
def MinLen(code):
    code = code.strip('?')
    l = len(code)
    if l == 0:
        return 1
    for k in range(1,l):
        subs = [code[i*k:i*k+k] for i in range(-(-l//k))]
        Sub = '?'*k
        val = True
        for s in subs:
            for i in range(len(s)):
                if Sub[i] == '?':
                    Sub = Sub[:i]+s[i]+Sub[i+1:]
                elif s[i] != '?' and s[i] != Sub[i]:
                    val = False
                    break
        if val:
            return k
    return l

                

    
total = 0
for code in BarCodes:
    m = MinLen(code)
    #print(m, code)
    total += m
print(total)

"Part two"
print(MinLen("".join(BarCodes)))