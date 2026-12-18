#Higher order function

#pass function as arguments
def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def func(math,a,b):
    result=math(a,b)
    print(f"Result: {result}")

func(add,10,20)
func(sub,30,5)
func(mul,7,3)

#a function return other function 
def operation(math):
    def add(a,b):
        return a+b
    def mul(a,b):
        return a*b
    if(math=="add"):
        return add
    if(math=="mul"):
        return mul
result=operation("add")
print("Answer: ",result(10,20))
result=operation("mul")
print("Answer: ",result(5,4))