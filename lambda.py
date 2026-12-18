#lambda

#with no arguments
result=lambda :"Hello world!"
print(result())

#with arguments
result=lambda a: a+10
print(result(20))

#with multiple arguments
result=lambda a,b:a*b
print(result(2,4))

#with conditional expression
result=lambda a: "Even" if a%2==0 else "Odd"
print(result(20))