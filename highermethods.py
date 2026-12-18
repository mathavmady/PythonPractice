#map -> transform
numbers=[1,2,3,4]
result=list(map((lambda n:n*2),numbers))
print(result)

#filter -> select
numbers=[1000,2000,3000]
result=list(filter(lambda n:n>1000,numbers))
print(result)

#reduce -> combine
from functools import reduce
numbers=[1,2,3,4]
result=reduce(lambda a,b:a+b,numbers)
print(result)
