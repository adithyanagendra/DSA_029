#Types of Searching
#linear search: it checks with adjacent values.its technique where you check each element one by one until you find the target.
'''11 22 33 33 55 21
   0  1  2  4  
   target = 55
   algorithm:
   1.start with index 0
   2.compare each element with target
   3.if matches -> return index value 
   4. 
'''
'''arr = list(map(int, input("Enter elements:").split()))
target = int(input("enter element to be searched:",i))
found = False
for i in range(len(arr)):
    if arr[i] == target:
        print("Element found at index:", i)
        found = True
        break
if not found:
    print("Element not found !!!!")'''