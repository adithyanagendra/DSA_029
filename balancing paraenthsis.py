#check balance of the parenthesis
#check Balance of the parenthesis
'''s=input("Enter an expression:")
stack=[]
valid= True
for ch in s:
    if ch in "({[":
        stack.append(ch)
    elif ch in ")}]":
        if len(stack)==0:
            valid = False
            break
        top= stack.pop()
        if (ch==')' and top!='(') or \
        (ch=='}' and top!='{') or \
        (ch==']' and top!='['):
            valid=False
            break
if len(stack)!=0:
    valid=False
if valid:
    print("Balanced.....")
else:
    print("Not Balanced")'''

'''s=input("enter an expression")
stack=[]
result=""
for ch in s:
    if ch=='(':
        stack.append (ch)
        result+=ch
    elif ch==')':
        if len(stack)>0:
            stack.pop()
            result+=ch
    else:
        result='('+result+')'
while len(stack)>0:
    result+=')'
    stack.pop()
print("balanced :",result())'''

#infix to postfix conversion
#infix to postfix conversion
'''s=input("Enter infix expression:")
stack=[]
result=""
priority = {'+': 1, '-': 1, '*': 2, '/': 2}
for ch in s:
    if ch.isalnum():
        result+=ch
    elif ch=='(':
        stack.append(ch)
    elif ch==')':
        while stack and stack[-1] !='(' and priority(stack[-1]):
            result+=stack.pop()
        stack.append(ch)
while stack:
    result+=stack.pop()
print("Postfix:",result)'''

#postfix evaluation
s=input("Enter infix expression:")
stack=[]
for ch in s:
    if ch.isdigit():
        stack.append(int(ch))
    else:
        b= stack.pop()
        a= stack.pop()
        if ch=='+': stack.append(a+b)
        elif ch=='-': stack.append(a-b)
        elif ch=='*': stack.append(a*b)
        elif ch=='/': stack.append(a//b)
print("Result", stack[0])
