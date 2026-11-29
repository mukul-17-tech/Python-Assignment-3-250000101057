lst = [1, 2, 2, 3, 4, 4, 5, 1]
unique = []
for n in lst:
    if n not in unique:
        unique.append(n)
print("Original:", lst)
print("Without duplicates:", unique)