import random

def odd_even_process():
    odd = []
    even = []

    while len(odd) < 5:
        n = random.randint(1, 50)
        if n % 2 != 0:
            odd.append(n)

    while len(even) < 4:
        n = random.randint(1, 50)
        if n % 2 == 0:
            even.append(n)

    print("Odd list:", odd)
    print("Even list:", even)

    odd[2] = even
    print("After replacing 3rd element:", odd)

    flat = []
    for item in odd:
        if isinstance(item, list):
            for x in item:
                flat.append(x)
        else:
            flat.append(item)

    flat.sort()
    print("Final sorted list:", flat)

odd_even_process()
