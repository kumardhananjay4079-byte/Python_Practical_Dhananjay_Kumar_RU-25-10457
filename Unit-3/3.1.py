
# Name: Dhananjay Kumar
# Roll Number: RU-25-10457
# Unit: 3
# Question: 3.1

class BankAccount:

    total_accounts = 0
    interest_rate = 5

    def __init__(self, account_number, name, balance=0):
        if not self.validate_account(account_number):
            raise ValueError("Invalid Account Number")

        self._account_number = account_number
        self.name = name
        self.__balance = balance
        self.history = []

        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account(number):
        return number.isdigit() and len(number) >= 5

    def deposit(self, amount):
        if amount <= 0:
            print("Invalid Amount")
            return

        self.__balance += amount
        self.history.append(f"Deposited: {amount}")
        print("Amount Deposited Successfully")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid Amount")
        elif amount > self.__balance:
            print("Insufficient Balance")
        else:
            self.__balance -= amount
            self.history.append(f"Withdrawn: {amount}")
            print("Withdrawal Successful")

    def transfer(self, other, amount):
        if amount <= 0 or amount > self.__balance:
            print("Transfer Failed")
            return

        self.__balance -= amount
        other.__balance += amount

        self.history.append(f"Transferred: {amount}")
        other.history.append(f"Received: {amount}")

        print("Transfer Successful")

    def show_balance(self):
        print("Account Holder:", self.name)
        print("Account Number:", self._account_number)
        print("Balance:", self.__balance)

    def show_history(self):
        print("\nTransaction History:")
        for item in self.history:
            print(item)

    @classmethod
    def update_interest_rate(cls, rate):
        cls.interest_rate = rate
        print("Interest Rate Updated:", rate, "%")


accounts = {}

while True:
    print("\n===== BANK MANAGEMENT SYSTEM =====")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Check Balance")
    print("6. Transaction History")
    print("7. Update Interest Rate")
    print("8. Total Accounts")
    print("9. Exit")

    choice = input("Enter choice: ")

    try:
        if choice == "1":
            number = input("Enter Account Number: ")

            if number in accounts:
                print("Account Already Exists")
                continue

            name = input("Enter Name: ")
            balance = float(input("Enter Opening Balance: "))

            if balance < 0:
                print("Opening balance cannot be negative")
                continue

            accounts[number] = BankAccount(number, name, balance)
            print("Account Created Successfully")

        elif choice in ["2", "3", "5", "6"]:
            number = input("Enter Account Number: ")

            if number not in accounts:
                print("Account Not Found")
                continue

            account = accounts[number]

            if choice == "2":
                account.deposit(float(input("Enter Amount: ")))

            elif choice == "3":
                account.withdraw(float(input("Enter Amount: ")))

            elif choice == "5":
                account.show_balance()

            else:
                account.show_history()

        elif choice == "4":
            sender = input("Enter Sender Account: ")
            receiver = input("Enter Receiver Account: ")

            if sender not in accounts or receiver not in accounts:
                print("Account Not Found")
                continue

            amount = float(input("Enter Transfer Amount: "))
            accounts[sender].transfer(accounts[receiver], amount)

        elif choice == "7":
            rate = float(input("Enter New Interest Rate: "))
            if rate < 0:
                print("Invalid Interest Rate")
            else:
                BankAccount.update_interest_rate(rate)

        elif choice == "8":
            print("Total Accounts:", BankAccount.total_accounts)

        elif choice == "9":
            print("Thank You!")
            break

        else:
            print("Invalid Choice")

    except ValueError as e:
        print("Error:", e)
