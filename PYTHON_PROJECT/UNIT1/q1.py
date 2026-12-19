
# Name:
# Roll No:
# Unit: 1
# Question: 1.1

import math

while True:
    print("\n--- MENU ---")
    print("1. Prime Factors and Prime Check")
    print("2. Armstrong and Palindrome")
    print("3. GCD and LCM")
    print("4. Numeric Pyramid")
    print("5. Future Option")
    print("0. Exit")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid input! Enter a number.")
        continue

    if choice == 0:
        print("Exiting program...")
        break

    elif choice == 1:
        n = int(input("Enter a number: "))

        if n <= 0:
            print("Enter a positive number.")
            continue

        factors = []
        prime_factors = []

        for i in range(1, n + 1):
            if n % i == 0:
                factors.append(i)

        for i in range(2, n + 1):
            if n % i == 0:
                is_prime = True
                for j in range(2, int(i ** 0.5) + 1):
                    if i % j == 0:
                        is_prime = False
                        break
                if is_prime:
                    prime_factors.append(i)

        print("Factors:", factors)
        print("Prime factors:", prime_factors)

        if len(factors) == 2:
            print("Prime Number")
        else:
            print("Not a Prime Number")

    elif choice == 2:
        n = int(input("Enter a number: "))

        if n < 0:
            print("Enter a non-negative number.")
            continue

        temp = n
        digits = len(str(n))
        total = 0

        while temp > 0:
            digit = temp % 10
            total += digit ** digits
            temp //= 10

        if total == n:
            print("Armstrong Number")
        else:
            print("Not an Armstrong Number")

        if str(n) == str(n)[::-1]:
            print("Palindrome Number")
        else:
            print("Not a Palindrome Number")

    elif choice == 3:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        gcd = math.gcd(a, b)

        if gcd == 0:
            lcm = 0
        else:
            lcm = abs(a * b) // gcd

        print("GCD =", gcd)
        print("LCM =", lcm)

    elif choice == 4:
        rows = int(input("Enter number of rows: "))

        if rows <= 0:
            print("Enter positive rows.")
            continue

        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif choice == 5:
        pass
        print("Future option will be added.")

    else:
        print("Invalid choice!")
        continue
