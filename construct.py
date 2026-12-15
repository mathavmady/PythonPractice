#default constructor
class Student:
   def __init__(self):
      self.name="Mady" 

   def display(self):
     print(self.name)

s1=Student()
s1.display()

#parameterised constructor

class Student2:
   def __init__(self,name,age):
      self.name=name
      self.age=age

   def display(self):
      print(f"Name:{self.name}, Age:{self.age}")
s1=Student2("mady",21)
s1.display()

#Constructor OVerloading
class Student3:
   def __init__(self,name="Unknown",age=None):
      self.name=name
      self.age=age
   def display(self):
      print(f"{self.name},{self.age}")
s1=Student3("Mady")
s1.display()
s2=Student3("Mady",21)
s2.display()
s3=Student3(age=21)
s3.display()
s4=Student3()
s4.display()

#Construtor with variable arguments
class Student4:
   def __init__(self,*details):
      self.details=details

   def display(self):
      print(self.details)

s1=Student4("Mady")
s1.display()
s2=Student4("Mady",21)
s2.display()

#Construtor with Keyword arguments
class Student5:
   def __init__(self,**details):
      self.details=details

   def display(self):
      print(self.details)

s1=Student5(name="Mady")
s1.display()
s2=Student5(name="Mady",age=21)
s2.display()