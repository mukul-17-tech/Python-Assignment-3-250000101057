lst = [45, 12, 89, 3, 67, 23]
largest = lst[0]
smallest = lst[0]
for n in lst:
    if n > largest:
        largest = n
    if n < smallest:
        smallest = n
print("Largest:", largest)
print("Smallest:", smallest)