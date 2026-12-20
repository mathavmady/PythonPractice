#callback function
def greet():
    print("Hello world!")

def display(callback):
    print("Display: ")
    callback()

display(greet)

#callback with argument
def greet(name):
    print("Hello", name)
def display(callback):
    print("Display:")
    callback("Python")
display(greet)


def greet(name):
    print("Hello", name)

def display(callback,name):
    print("Display:")
    callback(name)
display(greet,"Python")