#iterator and iterable
number=[1,2,3,4]
result=iter(number)
print(next(result))

#custom iterator

class Number:
     def __init__(self,limit):
          self.num=1
          self.limit=limit

    #iterator
     def __iter__(self):
          return self

     #next
     def __next__(self):
          if self.num<=self.limit:
               result=self.num
               self.num+=1
               return result
          else:
                raise StopIteration
num=Number(5)
for i in num:
     print(i)