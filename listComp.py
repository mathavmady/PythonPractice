#List Comprehension

#with no condition
numbers=[1,2,3,4]
result=[i for i in numbers]
print(numbers)

#with condition
result=[i for i in numbers if i%2==0]
print(result)

#with if-else
result=["Even" if i%2==0 else "Odd" for i in numbers]
print(result)