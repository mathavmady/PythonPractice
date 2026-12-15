def fun():
    print("no args function")
fun()

# Argumental functions: 

#default args
def sub(a,b=10):
    return a-b
print(sub(20))

#positional Arguments
def fun2(a,b):
    print(a+b)
fun2(10,20)

#Keyword

def add(a,b):
    print(a+b)
add(b=10,a=5)

# use *args

def add2(*num):
    tot=0
    for i in num:
        tot+=i
    print(tot)
add2(10,20,30)

# use **kvargs
print()
def det(**details):
    print("User profile")
    for key,value in details.items():
        print(f"{key}:{value}")
det(name="mady",age=21,branch="AD")

#return 

#single return

def add3(a,b):
    return a+b
print(add3(10,10))

#multiple return

def add4(a,b):
    return a+b,a-b
print(add4(10,20)[1])
x,y=add4(10,20)
print(x)
print(y)