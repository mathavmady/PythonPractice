#pure function
a=10
def add(a,b):
    return a+b
print(add(a,20))

#impure function
a=20
def add(b):
    global a
    a+=b
add(10)
print(a)

