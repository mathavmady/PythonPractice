#polymorphism

#compile-time polymorphism
class Child: 
    def factory(self,a,b=0,c=0):
        print(a+b+c)

c=Child()
c.factory(10)
c.factory(10,20)

#runtime polymorphism
class Parent:
    def home(self):
        print("Parent home")

class Child(Parent): 
    def home(self):
        print("Child home")
        super().home()

c=Child()
c.home()

#Duck typing
class Parent:
    def home(self):
        print("Parent home")

class Child: 
    def home(self,p):
        p.home()
p=Parent()
c=Child()
c.home(p)