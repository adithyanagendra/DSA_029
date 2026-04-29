''' 28 72 98 13 87 66 52 51 36
28 will swap with 13 which is the least number and the approach goes from left to right
   13 72 98 28 87 66 52  51 36
   13 28 98 72 87 66 52 51 36
   13 28 36 72 87 66 52 51 98
   13 28 36 51 87 66 52 72 98
   13 28 36 51 52 66 87 72 98
   13 28 36 51 52 66 72 87 98
   approach:
   1.start from first index where i =0 
   2.assume current positio is minimum
   3.search the rest of the array to find the acctuall minimum
   2-3 steps 
   for i:0-> n-1
   min_index=0
    for j:i+1 to n-1
if arr[j] <arr[min_index]
4.swap
swap arr[i] arr[min_index]
5.repeat till the last index
'''
arr=list(map(int,input("enter elements:").split()))
n=len(arr)
for i in range(n):
    min_index=i
    for j in range(i+1, n):
        if arr[j]< arr[min_index]:
            min_index=j
    arr[i],arr[min_index]=arr[min_index],arr[i]
print("Sorted array:",arr)
'''Dry run:
         i=0
         min_index=0`
         j-> 1to 4
         j=1-> 3<5 min_index=1
         j=2 ->8<3 f
         j=3 4<3 f
         j=4 2<3 true min_index=4
         final min index=4 value 2
         arr[0]<-> arr[4]
'''
