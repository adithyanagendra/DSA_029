'''
stack: it follows lifo  there are three functions called push(),pop(),peek().
two functions  isfull() when stack is overflow , isempty when stack is empty.
stack :organizing data
start         empty
push(1)       [1]
push(2)       [2,1]
push(3)       [3,2,1]
push(4)       stack is_full
is_full()

delete (pop())
pop()              removes ->3[2,1]
pop()              removes ->2  [1]
pop()              removes -> []
pop()                 stack empty  ->
is_empty()
'''
#stack operations

'''stack = []
#push
stack.append(11)
stack.append(22)

print(stack)

#pop
stack.pop()
print(stack)
stack.pop()
print(stack)

#peek
#print(stack[-1])

#size
print(len(stack))

print(len(stack)==0)'''

# is full condition
'''stack =[]
size= 2
if len(stack)<size:
    stack.append(10)
else:
    print("Stack overflow....")
if len(stack)<size:
    stack.append(20)
else:
    print("stack overflow...")

print(stack)'''
'''
is_empty()

applications of stack
1.call stack applications it stores functions calls in memory using recursion last function will be executed first

'''
'''def three():
    print("this is infinite functions-3")
def two():
    print("this is inside functions-2")
    three()
def one():
    print("this is inside function-1")
    two()
one()'''

#math model 
def count(n):
    if n==0:
        return
    print(n)
    count(n-1)
n=int(input("enter number:"))
count(n)
''' dry run:
count(3)
3 ->0
print(3)
call count(2)

count(2)
2->0
print(2)
call count(1)

count(1)
1->0
print()
call count(2)
return 0
return 1
return 2
retrun 3
'''