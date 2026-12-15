num=6

list=[0]*(num+1)

def fibo(n):
    if(n==0):
        return 0
    elif(n==1):
        return 1
    elif(list[n]!=0):
        return list[n]
    else:
        list[n]=fibo(n-1)+fibo(n-2)
        return list[n]

print(fibo(num))

def fib2(n):
    a=0
    b=1
    c=0
    if(n==0):
        return 0
    if(n==1):
        return 1
    while(n>1):
     c=a+b
     a=b
     b=c
     n-=1
    return c

print(fib2(num))