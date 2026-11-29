a = [1, 2, 3, 4, 5]
b = [4, 5, 6, 7, 8]
common = []
for n in a:
    if n in b:
        common.append(n)
print("Common elements:", common)