#closure function

#without argument
def outer():
    message="message"
    def inner():
        print(message)
    inner()
result=outer()

#with argument
def outer(a):
    def add(b):
        return a+b
    return add
result=outer(10)
print(result(20))