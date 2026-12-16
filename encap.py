#encapsulation

#traditional format of getter and setter
class BankAccount:
    def __init__(self,balance):
        self.__balance=balance

        #getter
    def get_balance(self):
        return self.__balance
        #setter
    def set_balance(self,amount):
        self.__balance+=amount
b=BankAccount(1000)
print(b.get_balance())
b.set_balance(2000)
print(b.get_balance())

#use @property 
class BankAccount:
    def __init__(self,balance):
        self.__balance=balance

        #getter
    @property
    def balance(self):
        return self.__balance
        #setter
    @balance.setter
    def balance(self,amount):
        self.__balance+=amount
b=BankAccount(4000)
print(b.balance)
b.balance=2000
print(b.balance)