'''bubble sort /adj value sort
p1: 5 1 4 8 6 3
    1 5 4 8 6 3
    1 4 5 8 6 3
    1 4 5 6 8 3
    1 4 5 6 3 8
p2: 1 4 5 6 3 8
    1 4 5 3 6 8
    1 4 3 5 6 8
    1 3 4 5 6 8
    1.a[0]>a[i+1]
    swap
    2.a[0]!>a[i+1]
    approach:
    1.start index 
    2.read array of size n
    3.for each pass compare adj element
    repeat for 0-> n-1:
    4.for j 0-> n-1:
    swap a[j],a[j+1]
    5.after each pass the largest element moves to the 
    6.repeat pass till all elemnets are sorted
'''
arr=list(map(int,input("enter elements:").split()))
n =len(arr)
for i in range(n):
    for j in range(n-i-1):
        if arr[j]>arr[j+1]:
            arr[j], arr[j+1]=arr[j+1],arr[j]
print("Sorted array",arr)


'''Dry run:
    arr=[5,3,8,4,2]
    n=5
    1.i=0
    2.j=0,1,2,3
    j=0
    arr[0]>arr[1]
    5>3
    3 5 8 4 2
    j=1
    arr[1]>arr[2]
    5>8 f
    3 5 8 4 2
    j=2
    arr[2]>arr[3]
    8>4 t
    3 5 4 8 2  
'''