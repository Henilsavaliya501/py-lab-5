def fahrenheit_to_celsius():
    f = [32, 68, 77, 104, 212]
    c = []

    for temp in f:
        c.append((temp - 32) * 5 / 9)

    print("Fahrenheit:", f)
    print("Celsius:", c)

fahrenheit_to_celsius()
