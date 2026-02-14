import random

def separate_pos_neg():
    lst = [random.randint(-50, 50) for _ in range(30)]
    pos = []
    neg = []

    for x in lst:
        if x >= 0:
            pos.append(x)
        else:
            neg.append(x)

    print("Original list:", lst)
    print("Positive numbers:", pos)
    print("Negative numbers:", neg)

separate_pos_neg()
