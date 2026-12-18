file=open("sample.txt",'r')

#read entire file
data=file.read()
print(data)

# Move the file pointer back to the beginning
file.seek(0)

#read single line from file
print(file.readline())

file.seek(0)

#read file in list
data2=file.readlines()
print(data2)

file.close()