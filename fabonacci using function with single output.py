n=int(input())
def Fibonnacci(n):
    if(n==1):
        return 0
    elif(n==2):
        return 1
    else:
        return Fibonnacci(n-1)+Fibonnacci(n-2)
v=Fibonnacci(n)
print(v)