n=int(input())
arr=(list(map(int,input().split())))
def sum(arr,n):
    if(n<=0):
        return 0
    else:
        return arr[n-1]+sum(arr,n-1)
s=sum(arr,n)
print(s)