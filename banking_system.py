
from abc import ABC, abstractmethod


# ABSTRACT PARENT CLASS
class BankAccount(ABC):

    def __init__(self, name, account_number, balance):
        self.name = name
        self.account_number = account_number
        self.__balance = balance

    @abstractmethod
    def account_type(self):
        pass

    # DEPOSIT MONEY
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Amount deposited successfully!")
        else:
            print("Invalid deposit amount!")

    # WITHDRAW MONEY
    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount!")
        elif amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawal successful!")
        else:
            print("Insufficient balance!")

    # CHECK BALANCE
    def check_balance(self):
        print("Available Balance: Rs.", self.__balance)

    # DISPLAY ACCOUNT DETAILS
    def account_details(self):
        print("\n----- ACCOUNT DETAILS -----")
        print("Name:", self.name)
        print("Account Number:", self.account_number)
        print("Account Type:", self.account_type())


# SAVINGS ACCOUNT
class SavingsAccount(BankAccount):

    def account_type(self):
        return "Savings Account"


# CURRENT ACCOUNT
class CurrentAccount(BankAccount):

    def account_type(self):
        return "Current Account"


# MAIN PROGRAM
def main():

    print("===== WELCOME TO PYTHON BANK =====")
    print("1. Savings Account")
    print("2. Current Account")

    try:
        account_choice = input("Choose Account Type: ")

        name = input("Enter Account Holder Name: ")
        account_number = input("Enter Account Number: ")
        balance = float(input("Enter Initial Balance: "))

        if balance < 0:
            print("Initial balance cannot be negative!")
            return

        if account_choice == "1":
            account = SavingsAccount(name, account_number, balance)

        elif account_choice == "2":
            account = CurrentAccount(name, account_number, balance)

        else:
            print("Invalid account type!")
            return

        while True:

            print("\n===== BANKING SYSTEM MENU =====")
            print("1. Deposit")
            print("2. Withdraw")
            print("3. Check Balance")
            print("4. Account Details")
            print("5. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                try:
                    amount = float(input("Enter deposit amount: "))
                    account.deposit(amount)
                except ValueError:
                    print("Please enter a valid number!")

            elif choice == "2":
                try:
                    amount = float(input("Enter withdrawal amount: "))
                    account.withdraw(amount)
                except ValueError:
                    print("Please enter a valid number!")

            elif choice == "3":
                account.check_balance()

            elif choice == "4":
                account.account_details()

            elif choice == "5":
                print("Thank you for using Python Bank!")
                break

            else:
                print("Invalid choice! Please try again.")

    except ValueError:
        print("Invalid input! Please enter correct details.")


if __name__ == "__main__":
    main()
