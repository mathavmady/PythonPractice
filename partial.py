#partial function
from functools import partial
def multi(a,b):
    return a-b
result=partial(multi,2) #(a=2,b=5)
print(result(5))
