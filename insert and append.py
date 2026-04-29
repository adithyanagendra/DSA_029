n=int(input("enter the size:"))
a=[]
for i in range (n):
    a.append(int(input("enter the element {}:")))
print("array before insertion:",a)
a.insert(2,10)
print("after insertion:",a) 