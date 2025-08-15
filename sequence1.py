m = 5
n = 5
for i in range (1,n+1): # rows
    for j in range(1,i): #space
        print(" ",end="")
    for k in range(1,m+1): # numbers
        print("*",end="")
    m = m - 1
    print()
    

