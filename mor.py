#Method Order Resolution

#child-> parent -> parent2 ->object
class Parent:
    def home(self):
        print("Parent home")

class Parent2:
    def home(self):
        print("Parent2 home")

class Child(Parent,Parent2):   #parent -> first and then parent2
    def factory(self):
        print("Child")

c=Child()
c.factory()
c.home()

#child-> parent2 -> parent ->object
class Parent:
    def home(self):
        print("Parent home")

class Parent2:
    def home(self):
        print("Parent2 home")

class Child(Parent2,Parent):  #parent2 -> first and then parent
    def factory(self):
        print("Child")

c=Child()
c.factory()
c.home()
