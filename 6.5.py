arr=[]
for i in range(20):
    arr+=[i+1]
print(list(filter(lambda x:x%6==0,arr)))