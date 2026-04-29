#Doubly Linked List
'''
1.Insert at begin

2.Insert at end 

3.Insert at position

4.Delete from beginning

5.Delete from end

6.Delete by value

7.Search an element

8.Reverse a DLL

9.Replace

10.Display forward and backward traversal
'''

from winreg import DeleteValue


class node:
    def __init__(self,data): #Creates Data,prev,next
        self.data=data
        self.next=None
        self.prev=None
        
def insert_at_begin(head,data): #Inserts from begin point onlyy 
    newnode=node(data)
    if head:
        head.prev=newnode
        newnode.next=head
    return newnode

def insert_at_end(head,data):
    newnode=node(data)
    if head is None:
        return newnode
    temp=head
    while temp.next:
        temp=temp.next
    temp.next=newnode
    newnode.prev=temp    
    return head    

def insert_at_position(head,data,pos):
    newnode=node(data)

    if pos==1:
        if head:
            head.prev=newnode
            newnode.next=head
        return newnode

    temp=head

    for _ in range(pos-2):
        if temp is None:
            return head
        temp=temp.next

    if temp is None:
        return head

    newnode.next=temp.next

    if temp.next:
        temp.next.prev=newnode

    temp.next=newnode
    newnode.prev=temp

    return head  

def delete_at_begin(head):
    if head is None:
        return None
    head=head.next
    if head:
        head.prev=None
    return head    
def delete_from_end(head):

    if head is None:
        return None
    temp=head
    if temp.next is None:
        return None
    while temp.next:
        temp=temp.next
    temp.prev.next=None
    return head     
def display(head): #To display the Nodes
    temp=head
    while temp:
        print(temp.data,end="<->")
        temp=temp.next
    print("None")
    
head = None
n = int(input("Enter the no of nodes: "))

for i in range(n):
    val = int(input("Enter the value: "))
    head = insert_at_position(head, val, i + 1)

head = delete_at_begin(head)

display(head)




#delete by value in a doubly linked list
class node:
    def __init__(self,data):
        self.data= data
        self.next= None
        self.prev= None
def delete_value(head, key):
    temp = head
    while temp:
        if temp.data==key:
            if temp.prev==None:
                head = temp.next
                if head:
                    head.prev= None
                    return head
            if temp.next==None:
                temp.prev.next= None
                return head
            temp.prev.next=temp.next
            temp.next.prev= temp.prev
        temp= temp.next
    return head

head= None
n= int(input("enter number of nodes:"))
for _ in range(n):
    val= int(input("enter the value:"))
    if head is None:
        head= node(val)
    else:
        temp= head
        while temp.next:
            temp=  temp.next
        new= node(val)
        temp.next= new
        new.prev= temp
key= int(input("enter the value u wanna delete:"))
head= DeleteValue(head, key)
display(head)

#delete by value in a doubly linked list
class node:
    def __init__(self,data):
        self.data= data
        self.next= None
        self.prev= None

def search(head, key):
    temp= head
    pos= 1
    while temp:
        if temp.data==key:
            return pos
        temp=temp.next
        pos+= 1
    return -1
head= None
n= int(input("enter number of nodes:"))
for _ in range(n):
    val= int(input("enter the value:"))
    if head is None:
        head= node(val)
    else:
        temp= head
        while temp.next:
            temp=  temp.next
        new= node(val)
        temp.next= new
        new.prev= temp
key= int(input("enter the value u wanna search:"))
pos= search(head, key)
if pos != -1:
    print(key, "found at node:",pos)
else:
    print("Not Found ,")
display(head)
