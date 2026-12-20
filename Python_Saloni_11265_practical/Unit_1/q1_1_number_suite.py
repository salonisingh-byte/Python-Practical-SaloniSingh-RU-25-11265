# Name: Saloni Singh
# Roll Number: XXXX
# Unit: 1
# Question Number: 1.1 - Menu-Driven Number Theory & Pattern Suite


def read_number(message):
    """Take input as string and convert it to int (type casting) with validation."""
    while True:
        text = input(message)
        try:
            return int(text)
        except ValueError:
            print("Invalid input! Please enter a whole number.")


def prime_factors_and_check():
    n = read_number("Enter a number (2 or more): ")
    if n < 2:
        print("Number must be 2 or more.")
        return

    # prime check
    is_prime = True
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            is_prime = False
            break

    if is_prime:
        print(n, "is a prime number.")
    else:
        print(n, "is not a prime number.")

    # prime factors
    factors = []
    temp = n
    d = 2
    while temp > 1:
        if temp % d == 0:
            factors.append(d)
            temp = temp // d
        else:
            d += 1
    print("Prime factors of", n, "are:", factors)


def armstrong_and_palindrome():
    n = read_number("Enter a number: ")
    digits = str(n)

    # Armstrong: sum of (each digit ^ number of digits) == number
    power = len(digits)
    total = 0
    for d in digits:
        total += int(d) ** power

    if total == n:
        print(n, "is an Armstrong number.")
    else:
        print(n, "is not an Armstrong number.")

    # Palindrome: number reads same in reverse
    if digits == digits[::-1]:
        print(n, "is a Palindrome.")
    else:
        print(n, "is not a Palindrome.")


def gcd_and_lcm():
    a = read_number("Enter first number: ")
    b = read_number("Enter second number: ")
    x, y = a, b

    # Euclid's method using % operator
    while y != 0:
        x, y = y, x % y
    gcd = x

    if gcd == 0:
        print("GCD and LCM are not defined for 0 and 0.")
        return
    lcm = abs(a * b) // gcd
    print("GCD =", gcd)
    print("LCM =", lcm)


def number_pyramid():
    rows = read_number("Enter number of rows: ")
    for i in range(1, rows + 1):
        print(" " * (rows - i), end="")
        for j in range(1, i + 1):
            print(j, end=" ")
        print()


# ---------------- Main menu ----------------
while True:
    print("\n===== NUMBER SUITE MENU =====")
    print("1. Prime factors & prime check")
    print("2. Armstrong & Palindrome check")
    print("3. GCD & LCM")
    print("4. Number pyramid pattern")
    print("5. Coming soon...")
    print("6. Exit")
    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        prime_factors_and_check()
    elif choice == "2":
        armstrong_and_palindrome()
    elif choice == "3":
        gcd_and_lcm()
    elif choice == "4":
        number_pyramid()
    elif choice == "5":
        print("This option is not ready yet.")
        pass  # placeholder for a future option
    elif choice == "6":
        print("Thank you! Program ended.")
        break
    else:
        print("Invalid choice! Try again.")
        continue
