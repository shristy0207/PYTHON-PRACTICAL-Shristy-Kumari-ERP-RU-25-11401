
# Name:
# Roll No:
# Unit: 2
# Question: 2.3

import math

class NegativeSqrtError(Exception):
    pass

history = []

def calculator(op, a, b=None):

    if op == "add":
        return a + b

    elif op == "subtract":
        return a - b

    elif op == "multiply":
        return a * b

    elif op == "divide":
        return a / b

    elif op == "power":
        return a ** b

    elif op == "sqrt":
        if a < 0:
            raise NegativeSqrtError("Negative square root!")
        return math.sqrt(a)

    elif op == "log":
        return math.log(a)

    elif op == "sin":
        return math.sin(math.radians(a))

    elif op == "cos":
        return math.cos(math.radians(a))

    elif op == "tan":
        return math.tan(math.radians(a))

    else:
        raise ValueError("Invalid operation")

while True:

    print("\n--- SCIENTIFIC CALCULATOR ---")
    print("add, subtract, multiply, divide")
    print("power, sqrt, log, sin, cos, tan")
    print("exit")

    op = input("Enter operation: ").lower()

    if op == "exit":
        break

    try:
        a = float(input("Enter first number: "))

        b = None

        if op in ["add", "subtract", "multiply",
                  "divide", "power"]:
            b = float(input("Enter second number: "))

        result = calculator(op, a, b)

    except ValueError as e:
        print("Value Error:", e)

    except ZeroDivisionError:
        print("Cannot divide by zero!")

    except OverflowError:
        print("Result is too large!")

    except NegativeSqrtError as e:
        print(e)

    else:
        print("Result:", result)
        history.append((op, a, b, result))

    finally:
        print("Audit: Calculation attempt completed.")

print("\n--- CALCULATION HISTORY ---")

for item in history:
    print(item)
