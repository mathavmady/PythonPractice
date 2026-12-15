#object without args
class Student:
    name="mady"
    age=21
    def display(self):
        print(f"Name: {self.name}, Age: {self.age}")
s1=Student()
s1.display()


#object with args:

class Car:
    def __init__(self,name):
        self.name=name
    def display(self):
        print("Name: ",self.name)
s1=Car("Aadi")
s1.display()