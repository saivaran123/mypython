a=1111
num=111
b=0
b=(b*10)+a%10
a=a//10
b=(b*10)+a%10
a=a//10
b=(b*10)+a%10
a=a//10
if (b==num):
   print( "it is palindrome" )
else :
   print( " it is not" )
   