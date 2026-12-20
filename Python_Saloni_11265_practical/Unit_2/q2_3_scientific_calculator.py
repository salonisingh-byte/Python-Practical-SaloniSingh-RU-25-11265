# Name: Saloni Singh
# Roll Number: XXXX
# Unit: 2
# Question Number: 2.3 - Fault-Tolerant Scientific Calculator & Logger

import math


class NegativeSqrtError(Exception):
    """Custom exception for square root of a negative number."""
    pass


history = []        # stores all valid calculations
error_count = 0     # counts failed attempts

one_input_ops = ["sqrt", "log", "sin", "cos", "tan"]
two_input_ops = ["add", "sub", "mul", "div", "pow"]


def calculate(op, a, b=0):
    if op == "add":
        return a + b
    elif op == "sub":
        return a - b
    elif op == "mul":
        return a * b
    elif op == "div":
        return a / b                      # may raise ZeroDivisionError
    elif op == "pow":
        return math.pow(a, b)             # may raise OverflowError
    elif op == "sqrt":
        if a < 0:
            raise NegativeSqrtError("Square root of a negative number is not allowed.")
        return math.sqrt(a)
    elif op == "log":
        return math.log(a)                # raises ValueError if a <= 0
    elif op == "sin":
        return math.sin(math.radians(a))  # angle in degrees
    elif op == "cos":
        return math.cos(math.radians(a))
    elif op == "tan":
        return math.tan(math.radians(a))
    else:
        raise ValueError("Unknown operation: " + op)


print("===== SCIENTIFIC CALCULATOR =====")
print("Operations:", ", ".join(two_input_ops + one_input_ops))
print("Type 'exit' to stop. (Trigonometric angles are in degrees)")

while True:
    op = input("\nEnter operation: ").strip().lower()
    if op == "exit":
        break

    try:
        if op not in one_input_ops and op not in two_input_ops:
            raise ValueError("Unknown operation: " + op)
        a = float(input("Enter first number: "))
        b = 0
        if op in two_input_ops:
            b = float(input("Enter second number: "))
        result = calculate(op, a, b)

    except ZeroDivisionError:
        error_count += 1
        print("Error: Cannot divide by zero!")
    except NegativeSqrtError as e:
        error_count += 1
        print("Error:", e)
    except OverflowError:
        error_count += 1
        print("Error: Result is too large to calculate!")
    except ValueError as e:
        error_count += 1
        print("Error: Invalid input or math domain error ->", e)
    else:
        # runs only when no error happened
        print("Result =", result)
        history.append({"operation": op, "a": a, "b": b, "result": result})
    finally:
        # runs every time
        print("[Audit] Valid calculations:", len(history), "| Errors:", error_count)

print("\n===== CALCULATION HISTORY =====")
if len(history) == 0:
    print("No calculations done.")
for i, item in enumerate(history, start=1):
    print(i, ".", item["operation"], "(", item["a"], ",", item["b"], ") =", item["result"])
