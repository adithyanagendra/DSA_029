#hashing
#item -> key value
#KEY     VALUE
#VIJAY   6.2,98
#ADITHYA 6.0,90
# 1 1 2 3 3 3 3 3 3 4 4 5 6 6 6
#1=2
arr= list(map(int, input("enter the elements:").split()))
freq={}
for num in arr:
    if num in freq:
        freq[num]+=1
    else:
        freq[num]=1
for key in freq:
    print(key, ":", freq[key], "Times.") 

#arr= 1 1  2 3 3 4
#freq= {}
#for i in arr :    for 1 in arr:      for 2 i arr:      for 3 in arr:      for 3 in arr:          for 4 in arr:
#if i in freq:     if 1 in freq:     if 2 in freq     if 2 in freq        if 3 in freq:           if 4 in freq
#flase             True              false             false              true                       false

#else:         
#freq[1]= 1        freq[2]= 1     freq[3]=1     freq[4]=1

#TASK
arr= list(map(int,input("enter the number:").split()))
n= int(input("enter total number count:"))
e_sum= n*(n+1)//2
o_sum=sum(arr)
print("Missing number:", e_sum-o_sum)