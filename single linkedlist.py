'''class node:
    def __init__(self,data):
        self.data=data
        self.next=None
n=int(input("enter number of nodes:"))
head= None
for i in range(n):
    val=int(input("enter the value: "))
    newnode= node(val)
    if head is None:
        head= newnode
     else:
        temp= head
        while temp.next:
            temp= temp.next
        temp.next= newnode
print("Linkedlist:", end=" ") 
temp=head  
while temp:
    print(temp.data, end="->")
    temp=temp.next
print("None")'''     

'''class node:
    def __init__(self,data):  
        self.data=data
        self.next=None
n=int(input("enter number of nodes:"))
head= None
for i in range(n):
    val=int(input("enter the value: "))
    newnode= node(val)
    if head is None:
        head= newnode
    else:
        temp= head
        while temp.next:
            temp= temp.next
        temp.next= newnode
x = int(input("enter values to insert at begining:"))
newnode= node(x)
newnode.next= head
head= newnode
print("Linkedlist:", end=" ")
temp= head
while temp:
    print(temp.data, end= "->")
    temp=temp.next
print("None")'''


'''class node:
    def __init__(self, data):
        self.data=data
        self.next=None
head=None
def insertbegin(data):
    global head
    newnode= node(data)
    newnode.next= head
    head= newnode

n=int(input("enter number of nodes:"))
for _ in range(n):
    val= int(input("enter the value"))
    insertbegin(val)
temp=head
while temp:
    print(temp.data,end= "->")
    temp=temp.next
print("Node")'''