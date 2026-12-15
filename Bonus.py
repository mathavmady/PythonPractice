recharge=float(input("Enter recharge amount: "))
balance=float(input("Enter balance: "))

if(recharge>=399.99 or balance>=1.5):
    print("Bouns provided")
else:
    print("Bonus not provided")