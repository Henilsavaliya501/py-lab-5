import random

def remove_duplicates():
    lst = [random.randint(1, 30) for _ in range(50)]
    print("Original list:", lst)

    unique = []
    for x in lst:
        if x not in unique:
            unique.append(x)

    print("After removing duplicates:", unique)

remove_duplicates()
