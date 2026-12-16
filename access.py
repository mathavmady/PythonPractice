#access specifier

class Teacher:
    name="mady"
    _age=21
    __mark=99
    def display(self):
        print(f"Name:{self.name} Age:{self._age} mark:{self.__mark}")

class Student(Teacher):
    def display(self):
        super().display()
        print(f"Name:{self.name}")
        print(f"Age:{self._age}")
        try:
          print(f"mark:{self.__mark}")
        except:
          print("No private access")

class Child:
    def display(self):
           print(f"Name:{Teacher.name}")
           print(f"Age:{Teacher._age}")
           try:
             print(f"mark:{Teacher.__mark}")
           except:
             print("No private access")
           finally:
                print(f"Mark: {Teacher._Teacher__mark}")  #name mangling

s=Student()
t=Teacher()
c=Child()
t.display
s.display()
c.display()