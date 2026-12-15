order_amount=int(input("Enter order amount: "))
day=input("Enter day: ").lower()
status=input("Enter status: ").lower()
if(order_amount>=1000 and (day=="sunday" or day=="saturday")):
    print("Discount provided")
elif(status=="goldmember"):
    print("Discount provided")
else:
    print("Discount not provided")