#manual method
n=int(input("enter the size of array:"))
a=[]
for i in range(n):
    ele=int(input("enter the elements"))
    a.append(ele)
print("unsorted array",a)
for i in range(n):
    for j in range(i,n-1):
        if a[i]<a[j+1]:
            a[i],a[j+1]=a[j+1],a[i]
print("sorted array",a)

#comprator thinking method:
#lambda function
'''n=int(input("enter no of elements"))
a=[]
for i in range (n):
    ele=int(input("enter element"))
    a.append(ele)
print("unsorted order:",a)
a.sort(key=lambda x : -x )
print("sorted array:",a)'''

#arrange string according to their len in decensing order if not consider asccii values
'''n=int(input("enter the value:"))
a=[]
for i in range(n):
    ele=input("enter the elements:")
    a.append(ele)
print("unsorted array",a)
a.sort(key=lambda x: len(x) , reverse=True)
print("sorted array",a)'''   