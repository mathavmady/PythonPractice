dup=[1,2,3,2,3,4]

visit=[False]*len(dup)

for i in range(0,len(dup)-1):
    for j in range(i+1,len(dup)):
        if(dup[i]==dup[j]):
            visit[j]=True

for i in range(0,len(dup)):
    if(visit[i]==False):
        print(dup[i])