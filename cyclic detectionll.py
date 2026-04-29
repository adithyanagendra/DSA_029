class node:
    def __init__(self,data):
        self.data=data
        self.next=None
head=None
def insert(data):
    global head
    newnode=node(data)
    newnode.next=head
    head=newnode
def delete(value):
    global head
    temp=head
    if temp and temp.data==value:
        head=temp.next
        return
    prev=None
    while temp and temp.data!=value:
        prev=temp
        temp=temp.next
    if temp is None:
        print("Value not in linkedlist......😑")
        return
    prev.next=temp.next
    print("Deleted value:",value)
#for seraching
def search(key):
    temp=head
    position= 1
    while temp:
        if temp.data == key:
            print("Element found in node:", position)
            return
        temp= temp.next
        position+= 1
    print("no node reflects the key...")
#for reverse:
def reverse():
    global head
    prev= None
    curr= head
    while curr:
        nextnode= curr.next
        curr.next= prev
        prev= curr
        curr= newnode
head= prev
#testing (create cycle)
def createcycle(pos):
    global head
    if pos == -1:
        return
    temp= head
    cyclenode= None
    index=0
    while temp.next:
        if index== pos:
            cyclenode= temp
        temp=  temp.next
    if cyclenode:
        temp.next= cyclenode
def detectcycle():
    slow= head
    fast= head
    while fast and fast.next:
        slow= slow.next
        fast= fast.next
        if slow==fast:
            print("Cycle detected")
            return
    print("No cycle")

def display():
    temp=head
    while temp:
        print(temp.data,end ="->")
        temp=temp.next
    print("None")

n=int(input("Enter number of nodes:"))
for _ in range(n):
    val=int(input("Enter value:"))
    insert(val)
print("Inserted linkedlist:")
display()
key=int(input("Enter the value of node to be deleted"))
delete(key)
print("\n Updated Linkedlist:")
display()
print("None")