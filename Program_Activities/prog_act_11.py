"""
Programming activity 1

Create a class called Square Use an __init__ method to store the square’s side length. 
Add three calculations for perimeter, area, and the diagonal of the square. 
"""

from math import sqrt

class Square:
    def __init__(self, length):
        self.length = length
        self.perimeter = length*4
        self.area = length**2
        self.diagonal = sqrt(2)*self.length

shape = Square(30)
print(f"""Square:
      \t Side length: {shape.length}
      \t Perimeter: {shape.perimeter}
      \t Area = {shape.area}
      \t Diagonal = {shape.diagonal}""")

""" 
Programming activity 2

Create a class that represents a bank account that accepts the owner’s name and starting balance.
Make the balance a private attribute, and add methods to view the balance and deposit money.
Test your class by creating an account with $100, depositing $50, and displaying the owner’s name and updated balance.
"""

class BankAccount:
    def __init__(self, user, start_bal):
        self.user = user
        self.__balance = start_bal

    def get_balance(self):
        print(f"{self.user}'s balance: ${self.__balance}")
        return

    def deposit(self, deposit):
        try:
            if deposit <= 0:
                raise ValueError
        except:
            print("Error: Deposit must be a number greater than 0")
            return
        self.__balance += deposit
        print(f"Deposited ${deposit} into {self.user}'s account")
        return

    def withdraw(self, withdraw):
        try:
            if withdraw <= 0:
                raise ValueError
        except:
            print("Error: Withdraw must be a number greater than 0")
            return
        if self.balance < withdraw:
            print("Not enough in account!")
        else:
            self.balance -= withdraw
            print(f"Withdrew ${withdraw} from {self.user}'s account")
        return

b_acc = BankAccount("Dave", 100)
b_acc.get_balance()
b_acc.deposit(50)
b_acc.get_balance()