t = (10, 20, 30)
# t[0] = 99   -> this would cause a TypeError (tuples are immutable)
print("Original tuple:", t)
new_t = (99,) + t[1:]
print("Modified tuple:", new_t)
new_t = t + (40, 50)
print("Extended tuple:", new_t)