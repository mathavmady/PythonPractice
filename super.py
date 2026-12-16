#super keyword

#Parent class method
class GrandParent:
    def land(self):
        print("GrandParent")
class Parent(GrandParent):
    def home(self):
        print("Parent")
class Child(Parent):
    def factory(self):
        print("Child")
        super().home()

c=Child()
c.factory()
c.land()
print()

#Parent Constructor
class Parent:
    def __init__(self):
        print("Parent Constructor")
class Child(Parent):
    def __init__(self):
        super().__init__()
        print("Child Constructor")
c=Child()

#super in multiple inheritance
class Parent:
    def home(self):
        print("Parent home")

class Parent2:
    def home(self):
        print("Parent2 home")
        super().home()

class Child(Parent2,Parent): 
    def factory(self):
        print("Child")
        super().home()

c=Child()
c.factory()
