#Direct recursion
'''def nums(n):
    if n==0:
        return
    print(n, end=" ")
    nums(n-1)
n=int(input("enter the number:"))
nums(n)

#task1
def nums(n):
    if n==11:
        return
    print(n, end=" ")
    nums(n+1)
n=int(input("enter the number:"))
nums(n)'''

#indirect recursion --
'''def funA(n):
  if n<=0:
      return
  print("A",n)
  funB(n-1)
def funB(n):
   if n<=0:
      return
   print("B",n)
   funA(n-1)
n=int(input("enter the value:"))
funA(n)

#example on indirect recursion:
def is_even(n):
   if n==0:
      return True
   return is_odd(n-1)
def is_odd(n):
   if n==0:
        return False
   return is_even(n-1)
n=int(input("enter the value of n:"))
if is_even(n):
   print("even")
else:
   print("odd")'''


#nested recursion
def fun(n):
    if n>10:
        return n-1
    return fun(fun(n+2))
n= int(input("enter the number:"))
print(fun(n))


  

