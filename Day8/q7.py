#Q7.Create a class BankAccount with:
#account number
#balance
#Add methods to deposit and withdraw money.

class Bankaccount:
    def __init__(self,account_no,balance,):
        self.account_no = account_no
        self.balance = balance

    def deposit(self,amount):
        self.balance = self.balance + amount

    def withdraw(self,amount):
        if amount <= self.balance:
            self.balance = self.balance - amount
        else:
            print("Insufficient balance")

    def display(self):
        print("Account Number :",self.account_no)
        print("Balance :",self.balance)

b1 = Bankaccount(99999,10000000)
b1.deposit(1000000)
b1.withdraw(50000)
b1.display()