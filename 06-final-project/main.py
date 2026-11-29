print("=== CALCULATOR ===")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")
print("0. Exit")
choice = input("Choose an option: ")
print("You chose:", choice)

while True:
    show_menu()
    choice = input("Choose an option: ").strip()

    if choice == "0":
        print("Goodbye!")
        break
     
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

    def show_menu():
    print()
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("0. Exit")


def read_number(prompt):
    """Read a number; return None if the input is not a valid number."""
    try:
        return float(input(prompt))
    except ValueError:
        return None


def main():
    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == "0":
            print("Goodbye!")
            break

        if choice not in ("1", "2", "3", "4"):
            print("Unknown option, please try again.")
            continue

        a = read_number("Enter first number: ")
        b = read_number("Enter second number: ")
        if a is None or b is None:
            print("Invalid number, please try again.")
            continue

        if choice == "1":
            print(a + b)
        elif choice == "2":
            print(a - b)
        elif choice == "3":
            print(a * b)
        else:
            if b == 0:
                print("Error: division by zero is not allowed.")
            else:
                print(a / b)


if __name__ == "__main__":
    main()
