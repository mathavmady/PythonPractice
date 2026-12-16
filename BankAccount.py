class BankAccount:
    def __init__(self,balance,name):
        self.__balance=balance
        self.name=name
        print(f"Account Holder: {self.name}")
        print(f"Initial Balance: {self.__balance}")

    
    def deposit(self,amount):
        self.__balance+=amount
        print(f"Deposited: {amount}")
    
    def withdraw(self,amount):
        if(self.__balance>0):
           print("Invalid withdrawal amount")
        elif(self.__balance-amount <1000):
            print("Minimum balance of 1000")
        else:
            self.__balance-=amount
            print(f"Withdrawn: {amount}")

    def display_balance(self):
        return self.__balance

class SavingsAccount(BankAccount):
    interest=5
    def __init__(self, balance,name):
        super().__init__(balance,name)

    def __cal_interest(self):
        return self.display_balance()* self.interest /100
    def display(self):
        print(f"Current Balance: {self.display_balance()}")
        print(f"Interest Rate: {self.interest}%")
        print(f"Interest Amount: {self.__cal_interest()}")

s=SavingsAccount(10000,"mady")
s.deposit(1000)
s.withdraw(2000)
s.display()

    