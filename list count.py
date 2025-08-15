a = [1,2,3,3,4,4,4,6,6]
b = []
for i in a:
    if i not in b:
        b.append(i)
print(b)
x = len(b)
print(f"no.of distinct values are {x}")