class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner          # public attribute
        self.__balance = balance    # private attribute (encapsulation)

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"{amount} deposited. New balance: {self.__balance}")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"{amount} withdrawn. Remaining balance: {self.__balance}")
        else:
            print("Insufficient balance!")

    def get_balance(self):
        return self.__balance


# Inheritance
class SavingsAccount(BankAccount):
    def __init__(self, owner, balance=0, interest_rate=5):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        interest = self.get_balance() * self.interest_rate / 100
        self.deposit(interest)


# Usage
acc = SavingsAccount("Utsab", 1000)
acc.deposit(500)
acc.withdraw(300)
acc.add_interest()

print("Final Balance:", acc.get_balance())