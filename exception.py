#exception handling

try:
    num=int(input("Enter a number: "))
    print(f"Answer: {888/num}")
except ZeroDivisionError:
    print("Use someother number")

#Multiple Exception Handling

try:
    num=int(input("Enter a number: "))
    print(f"Answer: {888/num}")
except ZeroDivisionError:
    print("Use someother number")
except ValueError:
    print("Provide integer as input")
except Exception as e:
    print(e)


#Custom Exception
class Insufficient(Exception):
    pass

class BankAccount:
    def __init__(self,balance):
        self.balance=balance
    def withdraw(self,amount):
      try:
        if(amount>self.balance):
           raise Insufficient("Insufficient Balance")
        else:
            if(self.balance-amount <1000):
                print("Need to maintain balance")
            else:
                self.balance-=amount
                print("Withdraw: ",amount)
                print("Remaining Balance: ",self.balance)
      except Insufficient as e:
          print(e)

b=BankAccount(10000)
b.withdraw(100)

#Exception Chaining

#Implicit
try:
    print(10/0)
except ZeroDivisionError:
    raise RuntimeError("Exception Occurs")

#Explicit
try:
    print(10/0)
except ZeroDivisionError as e:
    raise RuntimeError("Exception Occurs") from e

# Explicit with None

try:
    print(10/0)
except ZeroDivisionError:
    raise RuntimeError("Exception Occurs") from None
