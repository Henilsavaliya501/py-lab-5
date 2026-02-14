def to_uppercase():
    lst = ["python", "college", "pdeu", "coding", "list"]
    print("Original list:", lst)

    for i in range(len(lst)):
        lst[i] = lst[i].upper()

    print("Uppercase list:", lst)

to_uppercase()
