#Composed function

def add(x):
    return x+5
def mul(x):
    return x*2
result=add(mul(5))
print(result)


#separate function

def add(x):
    return x+5
def mul(x):
    return x*2
def compose(f,g):
    return lambda x:f(g(x))

result=compose(add,mul)
print(result(5))
