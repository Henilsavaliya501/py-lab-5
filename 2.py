import random

def find_positions():
    lst = [random.randint(1, 20) for _ in range(20)]
    print("List:", lst)

    num = int(input("Enter number to search: "))
    print("Positions:")
    for i in range(len(lst)):
        if lst[i] == num:
            print(i)

find_positions()
