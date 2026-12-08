arr = [10, 20, 30, 40, 50]
while True:
    print("\nArray:", arr)
    op = input("Enter operation (insert/delete/exit): ").lower()

    if op == "insert":
        pos = int(input("Enter index: "))
        val = int(input("Enter value: "))

        if 0 <= pos <= len(arr):
            arr.insert(pos, val)
            print("After insertion:", arr)
        else:
            print("Invalid index")

    elif op == "delete":
        pos = int(input("Enter index to delete: "))

        if 0 <= pos < len(arr):
            del arr[pos]
            print("After deletion:", arr)
        else:
            print("Invalid index")

    elif op == "exit":
        break

    else:
        print("Invalid operation")
