num=121
temp=num
rev=0
while(num>0):
    digit=num%10
    rev=rev*10+digit
    num//=10
if(rev==temp):
    print("Palindrome")
else:
    print("Not Palindrome")