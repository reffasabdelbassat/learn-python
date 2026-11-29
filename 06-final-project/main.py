print("=== CALCULATOR ===")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")
print("0. Exit")
choice = input("Choose an option: ")
print("You chose:", choice)
def show_menu():
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")

show_menu()
choice = input("Choose an option (1-4): ").strip()

if choice in ("1", "2", "3", "4"):
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    if choice == "1":
        print(a + b)
    elif choice == "2":
        print(a - b)
    elif choice == "3":
        print(a * b)
    else:
        if b == 0:
            print("Error: division by zero is not allowed")
        else:
            print(a / b)
else:
    print("Invalid choice")