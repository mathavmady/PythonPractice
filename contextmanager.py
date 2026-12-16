#Context manager

class MyContext():

    def __enter__(self):
        print("Resource Opened")
        return self
    def __exit__(self, exc_type, exc_value, tb):
        if exc_type:
            print("Exception: ",exc_value)
        return False  #exception propagates outside the with block
with MyContext():
    print("Inside with")
    10/0


class MyContext():

    def __enter__(self):
        print("Resource Opened")
        return self
    def __exit__(self, exc_type, exc_value, tb):
        if exc_type:
            print("Exception: ",exc_value)
        return True  #exception is suppressed
with MyContext():
    print("Inside with")
    10/0