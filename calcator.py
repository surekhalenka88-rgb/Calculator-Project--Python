while True:
    print("in calculator")
    print("1. addition")
    print("2. subtraction")
    print("3. multiplication")
    print("4. division")
    print("5. exit")

    choice = input("Enter choice: ")

    if choice == "5":
        print("Thank you")
        break

    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    if choice == "1":
        print("Result =", num1 + num2)
    elif choice == "2":
        print("Result =", num1 - num2)
    elif choice == "3":
        print("Result =", num1 * num2)
    elif choice == "4":
        print("Result =", num1 / num2)
    elif choice == "5":
        print("Result =", num1 % num2)
    else:
        print("Invalid choice")
