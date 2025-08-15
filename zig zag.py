n=int(input())
arr=[]
s=0
for i in range(n):
    n1= list(map(int,input().split()))
    arr.append(n1)
for i in range(n):
    s+=arr[0][i]
    s+=arr[n-1][i]
for j in range(1,n-1):
    s+=arr[j][n-1-j]
print(f"sum of the Zig-Zag pattern is:{s}")