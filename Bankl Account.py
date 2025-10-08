class BankAccount:
    # Class variable
    bank_name = "Python National Bank"

    # Constructor (instance variables)
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    # Method to deposit money
    def deposit(self, amount):
        self.balance += amount
        print(f"{self.owner} deposited ${amount}. New balance: ${self.balance}")

    # Method to withdraw money
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"{self.owner} withdrew ${amount}. New balance: ${self.balance}")
        else:
            print(f"Sorry {self.owner}, insufficient funds!")

    # Method to show balance
    def show_balance(self):
        print(f"{self.owner}'s balance: ${self.balance}")

# Create two accounts
acc1 = BankAccount("Alice", 100)
acc2 = BankAccount("Bob", 50)

# Perform some operations
acc1.deposit(50)
acc1.withdraw(30)
acc1.show_balance()

acc2.deposit(100)
acc2