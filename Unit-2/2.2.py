
# Name: Dhananjay Kumar
# Roll Number: RU-25-10457
# Unit: 2
# Question: 2.2

operations = 0

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def list_sum(data):
    if not data:
        return 0
    return data[0] + list_sum(data[1:])

def binary_search(data, target):
    if not data:
        return -1

    mid = len(data) // 2

    if data[mid] == target:
        return mid
    elif target < data[mid]:
        return binary_search(data[:mid], target)
    else:
        result = binary_search(data[mid + 1:], target)
        if result == -1:
            return -1
        return mid + 1 + result

def greet(name="Student"):
    print("Hello", name)

def calculate(a, b=10):
    global operations
    operations += 1
    return a + b

def main():
    global operations

    while True:
        print("\n===== FUNCTIONAL TOOLKIT =====")
        print("1. Fibonacci")
        print("2. Factorial")
        print("3. Recursive List Sum")
        print("4. Binary Search")
        print("5. Lambda, Filter and Map")
        print("6. Default and Keyword Arguments")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            n = int(input("Enter number of terms: "))
            for i in range(n):
                print(fibonacci(i), end=" ")
            print()

        elif choice == "2":
            n = int(input("Enter number: "))
            if n < 0:
                print("Negative number not allowed")
            else:
                print("Factorial:", factorial(n))

        elif choice == "3":
            data = list(map(int, input("Enter numbers: ").split()))
            print("Sum:", list_sum(data))

        elif choice == "4":
            data = sorted(map(int, input("Enter numbers: ").split()))
            target = int(input("Enter search value: "))
            print("Sorted List:", data)
            print("Position:", binary_search(data, target))

        elif choice == "5":
            data = list(map(int, input("Enter numbers: ").split()))

            cleaned = list(filter(lambda x: x >= 0, data))
            evens = list(filter(lambda x: x % 2 == 0, cleaned))
            squared = list(map(lambda x: x ** 2, evens))
            discounted = list(map(lambda x: x * 0.90, squared))

            print("Cleaned:", cleaned)
            print("Even Numbers:", evens)
            print("Squared:", squared)
            print("After 10% Discount:", discounted)

        elif choice == "6":
            name = input("Enter name: ")
            greet(name)
            print("Default Argument:", calculate(20))
            print("Keyword Argument:", calculate(b=5, a=15))
            print("Total Operations:", operations)

        elif choice == "7":
            print("Program Ended")
            break

        else:
            print("Invalid Choice")

main()
