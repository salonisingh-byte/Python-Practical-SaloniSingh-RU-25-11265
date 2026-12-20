# Name: Saloni Singh
# Roll Number: XXXX
# Unit: 2
# Question Number: 2.2 - Functional Data Pipeline & Recursive Toolkit

# global variable to count total operations
operations_count = 0


def count_operation():
    global operations_count      # we use 'global' to change the global variable
    operations_count += 1


# ---------- (a) Recursive functions ----------
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


def list_sum(numbers):
    if len(numbers) == 0:
        return 0
    return numbers[0] + list_sum(numbers[1:])


def binary_search(numbers, target, low, high):
    if low > high:
        return -1
    mid = (low + high) // 2
    if numbers[mid] == target:
        return mid
    elif target < numbers[mid]:
        return binary_search(numbers, target, low, mid - 1)
    else:
        return binary_search(numbers, target, mid + 1, high)


# ---------- (b) Default / keyword arguments and scope ----------
def greet(name, greeting="Hello", punctuation="!"):
    return greeting + ", " + name + punctuation


def scope_demo():
    # this is a LOCAL variable with the same name as the global one
    operations_count = 100
    print("Inside function (local operations_count):", operations_count)


def read_list(message):
    return [int(x) for x in input(message).split()]


# ---------- Main menu ----------
while True:
    print("\n===== FUNCTIONAL TOOLKIT =====")
    print("1. Fibonacci series (recursion)")
    print("2. Factorial (recursion)")
    print("3. Sum of list (recursion)")
    print("4. Binary search (recursion)")
    print("5. Default / keyword arguments & scope demo")
    print("6. Data pipeline (lambda, filter, map)")
    print("7. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        n = int(input("How many terms? "))
        series = []
        for i in range(n):
            series.append(fibonacci(i))
        print("Fibonacci:", series)
        count_operation()

    elif choice == "2":
        n = int(input("Enter a number: "))
        print("Factorial of", n, "=", factorial(n))
        count_operation()

    elif choice == "3":
        nums = read_list("Enter numbers separated by space: ")
        print("Sum =", list_sum(nums))
        count_operation()

    elif choice == "4":
        nums = read_list("Enter SORTED numbers separated by space: ")
        target = int(input("Number to search: "))
        pos = binary_search(nums, target, 0, len(nums) - 1)
        if pos == -1:
            print("Number not found.")
        else:
            print("Found at index", pos)
        count_operation()

    elif choice == "5":
        print(greet("Saloni"))                                   # default arguments
        print(greet("Saloni", "Good morning"))                   # positional argument
        print(greet(punctuation=".", name="Saloni", greeting="Hi"))  # keyword arguments
        scope_demo()
        print("Outside function (global operations_count):", operations_count)
        count_operation()

    elif choice == "6":
        nums = read_list("Enter numbers separated by space: ")
        # remove negative numbers
        clean = list(filter(lambda x: x >= 0, nums))
        # extract even numbers
        evens = list(filter(lambda x: x % 2 == 0, clean))
        # 10% discount on every value
        discounted = list(map(lambda x: x * 0.9, clean))
        # square of even numbers
        squares = list(map(lambda x: x ** 2, evens))
        print("After removing negatives:", clean)
        print("Even numbers           :", evens)
        print("After 10% discount     :", discounted)
        print("Squares of evens       :", squares)
        count_operation()

    elif choice == "7":
        print("Total operations executed:", operations_count)
        print("Bye!")
        break

    else:
        print("Invalid choice!")
