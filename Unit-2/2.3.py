
# Name: Dhananjay Kumar
# Roll Number: RU-25-10457
# Unit: 2
# Question: 2.3

import math

class NegativeSqrtError(Exception):
    pass

history = []

def calculator():
    while True:
        print("\n===== SCIENTIFIC CALCULATOR =====")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Power")
        print("6. Square Root")
        print("7. Logarithm")
        print("8. Sine")
        print("9. Cosine")
        print("10. Show History")
        print("11. Exit")

        choice = input("Enter choice: ")

        if choice == "11":
            break

        try:
            if choice == "10":
                print("\nCalculation History:")
                for item in history:
                    print(item)
                continue

            if choice in ["1", "2", "3", "4", "5"]:
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))

                if choice == "1":
                    result = a + b
                elif choice == "2":
                    result = a - b
                elif choice == "3":
                    result = a * b
                elif choice == "4":
                    result = a / b
                else:
                    result = a ** b

            elif choice == "6":
                a = float(input("Enter number: "))
                if a < 0:
                    raise NegativeSqrtError(
                        "Cannot calculate square root of negative number"
                    )
                result = math.sqrt(a)

            elif choice == "7":
                a = float(input("Enter number: "))
                result = math.log(a)

            elif choice == "8":
                a = float(input("Enter angle in degrees: "))
                result = math.sin(math.radians(a))

            elif choice == "9":
                a = float(input("Enter angle in degrees: "))
                result = math.cos(math.radians(a))

            else:
                print("Invalid Choice")
                continue

            if not math.isfinite(result):
                raise OverflowError("Result is too large")

        except ValueError:
            print("Error: Enter valid numeric values")

        except ZeroDivisionError:
            print("Error: Cannot divide by zero")

        except OverflowError as e:
            print("Overflow Error:", e)

        except NegativeSqrtError as e:
            print("Custom Error:", e)

        except (TypeError, Exception) as e:
            print("Calculation Error:", e)

        else:
            print("Result:", result)
            history.append(f"Choice {choice}: {result}")

        finally:
            print("Calculation Audit: Operation Completed")

calculator()
