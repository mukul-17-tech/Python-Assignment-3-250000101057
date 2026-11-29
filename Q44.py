a = [1, 2, 3]
b = a          # direct assignment (same list)
c = a.copy()   # independent copy
a.append(4)
print("a:", a)
print("b (assignment):", b)
print("c (copy):", c)