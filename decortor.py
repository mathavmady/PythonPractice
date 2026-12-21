#Decorator
def decorator(func):
    def wrap(a,b):
        if a<b:
            a,b=b,a
        result=func(a,b)
        return result
    return wrap

@decorator
def divide(a,b):
    return a/b
print(divide(2,10))

#Functional Arguments
def dec(func):
    def wrap(*args,**kwargs):
      result=func(*args)
      return result*2
    return wrap

def square(a):
    return a*a
print(square(5))