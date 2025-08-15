a=[1,9,2,3,6]
for i in range(0,len(a)):
        for j in range(i+1,len(a)):
        if a[i] < a[j]:
            a[j]=a[i]
            a[i]=a[j]
for i in range(0,len(a)):
    print(a[i],end="")
print(a)
