#declaration and assignment

#Empty list
value1=[]

#List with homogeneous datatype
value2=[1,2,3,4]

#List with heterogeneous datatype
value3=[10,"Python",3.14,True]

#Using list() contructor
value4=list((1,5,4,3))


#methods in list

a=[4,2,3]
a.insert(2,2.5)
a.append(4)
a.extend([1,6])
a.remove(2.5)
print(a.pop(3))
del a[0:2]
a.sort()
a.reverse()
print(a.count(3))
print(a.index(3))
print(a)

#iteration

b=[2,3,4]
for i in b:
    print(i)

for i,j in enumerate(b):
    print(f"index: {i} | value: {j}")

#coping

#coping references
l1=[1,2,3]
l2=l1
l2.append(4)
print(l1,l2)

#Shallow copy

a1=[1,2]
a2=a1.copy()
a2.append(3)
print(a1,a2)

#operators in list

a1=[1,2]
a2=[3,4]

#concat
print(a1+a2)
#rep
print(a1*2)
#mem
print(2 in a1)
print(3 not in a2)