def queue_program():
    queue = []

    while True:
        print("\n1. Enqueue")
        print("2. Dequeue")
        print("3. Display")
        print("4. Exit")

        ch = int(input("Enter choice: "))

        if ch == 1:
            item = int(input("Enter element: "))
            queue.append(item)
            print("Inserted")

        elif ch == 2:
            if len(queue) == 0:
                print("Queue is empty")
            else:
                print("Removed:", queue.pop(0))

        elif ch == 3:
            print("Queue:", queue)

        elif ch == 4:
            break

        else:
            print("Invalid choice")

queue_program()
