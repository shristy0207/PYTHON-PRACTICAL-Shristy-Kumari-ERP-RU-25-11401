
# Name:
# Roll No:
# Unit: 2
# Question: 2.2

operations = 0

# Recursive Fibonacci
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

# Recursive Factorial
def factorial(n):
    if n < 0:
        return "Invalid number"
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

# Recursive List Sum
def list_sum(lst):
    if len(lst) == 0:
        return 0
    return lst[0] + list_sum(lst[1:])

# Recursive Binary Search
def binary_search(lst, target, low, high):
    if low > high:
        return -1

    mid = (low + high) // 2

    if lst[mid] == target:
        return mid
    elif target < lst[mid]:
        return binary_search(lst, target, low, mid - 1)
    else:
        return binary_search(lst, target, mid + 1, high)

# Default and keyword arguments
def greet(name, course="Python"):
    global operations
    operations += 1
    print("Name:", name)
    print("Course:", course)

def add(a, b=0):
    global operations
    operations += 1
    return a + b

while True:
    print("\n--- MENU ---")
    print("1. Fibonacci")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Binary Search")
    print("5. Function Arguments and Scope")
    print("6. Data Pipeline")
    print("0. Exit")

    ch = int(input("Enter choice: "))

    if ch == 0:
        break

    elif ch == 1:
        n = int(input("Enter number of terms: "))
        for i in range(n):
            print(fibonacci(i), end=" ")
        print()

    elif ch == 2:
        n = int(input("Enter number: "))
        print("Factorial:", factorial(n))

    elif ch == 3:
        lst = list(map(int, input("Enter numbers: ").split()))
        print("Sum:", list_sum(lst))

    elif ch == 4:
        lst = sorted(map(int, input("Enter numbers: ").split()))
        target = int(input("Enter target: "))

        result = binary_search(lst, target, 0, len(lst) - 1)
        print("Sorted List:", lst)
        print("Index:", result)

    elif ch == 5:
        greet("Rahul")
        greet(course="Python", name="Aman")
        print("Addition:", add(10, 20))
        print("Total Operations:", operations)

    elif ch == 6:
        nums = list(map(int, input("Enter numbers: ").split()))

        clean = list(filter(lambda x: x >= 0, nums))
        even = list(filter(lambda x: x % 2 == 0, clean))
        discounted = list(map(lambda x: x * 0.9, clean))
        squared = list(map(lambda x: x ** 2, clean))

        print("Clean List:", clean)
        print("Even Numbers:", even)
        print("Discounted Values:", discounted)
        print("Squared Values:", squared)

    else:
        print("Invalid Choice")
