
# Name: Dhananjay Kumar
# Roll Number: RU-25-10457
# Unit: 1
# Question: 1.1

while True:
    print("\n===== NUMBER THEORY MENU =====")
    print("1. Prime Check and Prime Factors")
    print("2. Armstrong and Palindrome")
    print("3. GCD and LCM")
    print("4. Numeric Pyramid")
    print("5. Future Option")
    print("6. Exit")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Please enter a valid number!")
        continue

    if choice == 1:
        n = int(input("Enter a number: "))

        if n > 1:
            prime = True
            for i in range(2, n):
                if n % i == 0:
                    prime = False
                    break

            if prime:
                print(n, "is Prime")
            else:
                print(n, "is not Prime")
        else:
            print("Not a Prime Number")

        print("Prime Factors:")
        temp = n
        for i in range(2, abs(n) + 1):
            while temp > 1 and temp % i == 0:
                print(i, end=" ")
                temp //= i
        if n <= 1:
            print("Not available")
        print()

    elif choice == 2:
        n = int(input("Enter a number: "))

        if n < 0:
            print("Negative numbers are not supported.")
            continue

        digits = str(n)
        power = len(digits)

        armstrong = sum(int(d) ** power for d in digits)

        if armstrong == n:
            print("Armstrong Number")
        else:
            print("Not an Armstrong Number")

        if digits == digits[::-1]:
            print("Palindrome Number")
        else:
            print("Not a Palindrome Number")

    elif choice == 3:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        x, y = abs(a), abs(b)

        while y != 0:
            x, y = y, x % y

        gcd = x

        if gcd == 0:
            lcm = 0
        else:
            lcm = abs(a * b) // gcd

        print("GCD =", gcd)
        print("LCM =", lcm)

    elif choice == 4:
        rows = int(input("Enter number of rows: "))

        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif choice == 5:
        pass

    elif choice == 6:
        print("Program Exited!")
        break

    else:
        print("Invalid choice!")
        continue
