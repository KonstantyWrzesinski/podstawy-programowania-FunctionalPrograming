arr=[]
for i in range(20):
    arr+=[i+1]
print(arr)
print(list(map(lambda x:x*x*x,arr)))