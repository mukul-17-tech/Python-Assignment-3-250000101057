lst = [45, 12, 89, 3, 67, 23]
largest = lst[0]
second = None
for n in lst:
    if n > largest:
        second = largest
        largest = n
    elif n != largest and (second is None or n > second):
        second = n
print("Second largest:", second)