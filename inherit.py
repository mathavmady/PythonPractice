#single inheritance
class Parent:
    a=10
    def home(self):
        print("Parent")
class Child(Parent):
    def factory(self):
        print("Child",self.a)

c=Child()
c.factory()
c.home()
print()

#multilevel inheritance
class GrandParent:
    def land(self):
        print("GrandParent")
class Parent(GrandParent):
    def home(self):
        print("Parent")
class Child(Parent):
    def factory(self):
        print("Child")

c=Child()
c.factory()
c.home()
c.land()
print()

#hierarchy inheritance
class Parent:
    def home(self):
        print("Parent")
class Child(Parent):
    def factory(self):
        print("Child")
class Child2(Parent):
    def factory(self):
        print("Child2")

c=Child()
c.factory()
c.home()
c2=Child2()
c2.factory()
c2.home()
print()

#muliple inheritance
class Parent:
    def land(self):
        print("Parent")
class Parent2:
    def home(self):
        print("Parent2")
class Child(Parent,Parent2):
    def factory(self):
        print("Child")

c=Child()
c.factory()
c.land()
c.home()
