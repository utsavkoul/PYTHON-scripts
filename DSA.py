class Stack:
    def __init__(self,capacity):
        self.capacity=capacity
        self.arr=[None]*capacity
        self.top=-1
    def push(self,item):
        if self.is_Full():
            print("Stack Overflow")
            return
        self.top+=1
        self.arr[self.top]=item
    def pop(self):
        if self.is_Empty():
            print("Stack Undeflow")
            return
        item=self.arr[self.top]
        self.arr[self.top]=None
        self.top-=1
        return item
    def peek(self):
        if self.is_Empty():
            return None
            # ("Stack is empty")
        
        return self.arr[self.top]
    def is_Empty(self):
        return self.top==-1
    def is_Full(self):
        return self.top==self.capacity-1
stack=Stack(5)
stack.push(1)
stack.push(2)
stack.push(3)
stack.push(4)
print(stack.pop())
print(stack.pop())
print(stack.pop())
print(stack.pop())

print(stack.peek())
print(stack.is_Empty())
print(stack.is_Full())


class Queue:
    def __init__(self) -> None:
        self.arr=[]
    def Enqueue(self,item):
        self.arr.append(item)
    def Dequeue(self):
        if not self.is_Empty():
           return self.arr.pop(0)
        
    def is_Empty(self):
        return len(self.arr)==0
    def Display(self):
        print(self.arr)
    def peek(self):
        if len(self.arr):
          return self.arr[0].data
queue=Queue()

queue.Enqueue(1)
queue.Enqueue(2)
queue.Enqueue(3)
print(queue.Display())
queue.Dequeue()
queue.Dequeue()
print(queue.is_Empty())
print(queue.Display())

class CircularQueue:
    def __init__(self,capacity):
        self.capacity=capacity
        self.arr=[None]*capacity
        
        self.front=-1
        self.rear=-1
    def Enqueue(self,item):
        if self.is_Full():

           print("Queue is Full")
           return
        if self.front==-1:
            self.front=0
        self.rear=(self.rear+1)%self.capacity
        self.arr[self.rear]=item
    def Dequeue(self):
        if self.is_Empty():
            print("Queue is Empty")
            return None
        item=self.arr[self.front]
        if self.front==self.rear:
            self.front=-1
            self.rear=-1
        else:
            self.front=(self.front+1)%self.capacity
        return item
    def peek(self):
        if self.is_Empty():
            print("Queue is Empty")
            return None
        return self.arr[self.front]
    def is_Empty(self):
        return self.front == -1
    def is_Full(self):
        return (self.rear+1)%self.capacity==self.front
print("Circular Queues")
circularqueue=CircularQueue(5)
circularqueue.Enqueue(1)
circularqueue.Enqueue(2)
circularqueue.Enqueue(3)
circularqueue.Dequeue()
print(circularqueue.peek())
print(circularqueue.is_Empty())
print(circularqueue.is_Full())



# class Node:
#     def __init__(self,item) -> None:
#         self.item=item
#         self.next=None
# class LinkedList:
#     def __init__(self) -> None:
#         self.head=None
#     def append(self,item):
#         new_node=Node(item)
#         if self.head is None:
#             self.head=new_node
#             return
#         last=self.head
#         while last.next:
#             last=last.next
#         last.next=new_node
#     def insert_at_beginning(self,item):
#         new_node=Node(item)
#         new_node.next=self.head
#         self.head=new_node
#     def printlist(self):
#         current=self.head
#         while current:
#             print(current.item,end="")
#             current=current.next
#         print()
#     def insert_at_top(self,item):
#         new_node= Node(item)
#         new_node.next=self.head
#         self.head=new_node
#     def insert_at_specificpoint(self,item,position):
#         new_node=Node(item)
#         if (position==0):
#             new_node.next=self.head
#             self.head=new_node
#             return
#         current=self.head
#         for i in range(position-1):
#             if current is None:
#                 print("Index out of Range")
#             current=current.next
#         new_node.next=current.next
#         current.next=new_node
#     def deletion_from_top(self):
#         if self.head is None:
#             print("List is Empty")
#             return
#         current=self.head
#         self.head=current.next
#     def deletion_from_end(self):
#         if self.head is None:
#            return
#         if self.head.next is None:
#             self.head=None
#             return
#         second_last=self.head
#         while (second_last.next.next):
#             second_last=second_last.next
#         second_last.next=None
#     def deletion_from_specificpoint(self,position):
#         if self.head is None:
#             return
#         if position==0:
#             self.head=self.head.next
#             return
#         current=self.head
#         for i in range(position-1):
#            if current.next is None:
#                print("Index out of range")
#                current=current.next
#         if current.next is None:
#            print("Index out of range")
#         current.next=current.next.next 
#     def searching(self,item):
#         current=self.head
#         while(current):

#             if current.item==item:
#                return True
#             current=current.next
#         return False  
#     def reverse(self):
#         prev=None
#         current=self.head
#         while (current):
#         #     if current.next is None:
#         #         self.head=current
#         #     current=current.next
#         # self.head=None
#               next=current.next
#               current.next=prev
#               prev=current
#               current=next
#         self.head=prev
#     def sort(self):
#         arr=[]
#         current=self.head
#         while current:
#             arr.append(current.item)
#             current=current.next
#         for i in range(len(arr)):
#             for j in range(len(arr)-1-i):
#                 if arr[j]>arr[j+1]:
#                     arr[j],arr[j+1]=arr[j+1],arr[j]
#         print(arr)
#         self.head=Node(arr[0])
#         current=self.head
#         for data in arr[1:]:
#             current.next=Node(data)
#             current=current.next
#     def length(self):
#         count=0
#         current=self.head
#         while current:
#             count+=1
#             current=current.next
#         return count

# if __name__=="__main__":
#     linked_list=LinkedList()
#     print("linked list")
#     linked_list.append(1)
#     linked_list.append(2)
#     linked_list.append(3)
#     linked_list.append(2)
#     linked_list.append(1)
#     linked_list.append(0)
#     # linked_list.insert_at_beginning(1)
#     # linked_list.insert_at_specificpoint(2,1)
#     # linked_list.deletion_from_top()
#     # linked_list.deletion_from_end()
#     # linked_list.deletion_from_specificpoint(1)    
#     # print(linked_list.searching(1))
#     # linked_list.reverse()
#     # linked_list.sort()
#     print(linked_list.length())
#     linked_list.printlist()

class Node:
    def __init__(self,data) -> None:
        self.data=data
        self.next=None
        self.prev=None
class doublylinkedlist:
    def __init__(self) -> None:
        self.head=None
    def insert_at_beginning(self,data):
        new_node=Node(data)        
        if self.head is None:
            self.head=new_node
            return
        current=self.head
        new_node.next=current
        current.prev=new_node
        self.head=new_node
    def insert_in_middle(self,data,position):
        new_node=Node(data)
        current=self.head
        # while current:
        #     if count==position:
        #         return current
        #     current=current.next
        #     count+=1
        for i in range(position):
            current=current.next

        new_node.next=current.next
        current.next=new_node
        new_node.next.prev=new_node
        new_node.prev=current

    def append(self,data):
        new_node=Node(data)
        if self.head is None:
            self.head=new_node
            return
        last_node=self.head
        while last_node.next:
            last_node=last_node.next
        last_node.next=new_node
        new_node.prev=last_node
    def delete_head(self):
        if self.head is None:
            return "list is Empty"
        current=self.head
        self.head=current.next
        current.next.prev=None
        return current.data
    def delete_End(self):
        last_node=self.head
        while last_node.next:
            last_node=last_node.next
        second_last=last_node.prev
        second_last.next=None
        
        return last_node.data
    def delete_middle(self,position):
        current=self.head
        for i in range(position):
            current=current.next
        current.prev=current.next
        current.next.prev=current.prev
        # current.next=None
        # current.prev=None
        return current.data
    def search(self,data):
        current=self.head
        while current:
            if (current.data==data):
                return True
            current=current.next
    
    def printllist(self):
        current=self.head
        last_node=None
        while current:
            print(current.data ,   "->",end="")
            last_node=current
            current=current.next
            
        print("END")
        print("print from Reverse")
        while last_node:
            print(last_node.data ,   "->",end="")
            last_node=last_node.prev
            if last_node==self.head:
                return
        print("START")
        return
if __name__=='__main__':
    dlinkelist=doublylinkedlist()
    print("Doubly Linked List")
    # dlinkelist.append(1)
    # dlinkelist.append(3)
    # dlinkelist.append(5)
    # dlinkelist.append(7)
    # dlinkelist.append(8)
    # dlinkelist.insert_at_beginning(1)
    # dlinkelist.insert_in_middle(2,1)
    # dlinkelist.insert_in_middle(4,3)
    # dlinkelist.delete_head()
    # print(dlinkelist.delete_head())
    # print(dlinkelist.delete_End())
    # print(dlinkelist.delete_middle(3))
    # print(dlinkelist.search(2))

    # dlinkelist.printllist()

class circularlinkedlist:
    def __init__(self) -> None:
        self.head=None
    def append(self,data):
        if self.head is None:
            new_node=Node(data)
            self.head=new_node
            new_node.next=self.head
            return
        else:
            new_node=Node(data)
            current=self.head
            while current.next != self.head:
                current=current.next
            current.next=new_node
            new_node.next=self.head
    def print_list(self):
        current=self.head
        while current:
            print(current.data,end='')
            current=current.next
            if current==self.head:
                return
        print()
if __name__=='__main__':
    clinedlist=circularlinkedlist()
    print("Circular linked list")
    clinedlist.append(2)
    clinedlist.append(4)
    clinedlist.append(6)
    clinedlist.append(7)
    clinedlist.append(9)
    clinedlist.print_list()

class circulardoublylinkedlist:
    def __init__(self) -> None:
        self.head=None
    def append(self,data):
        new_node=Node(data)
        if self.head is None:
            self.head=new_node
            self.head.next=new_node
            self.head.prev=new_node
            return
        tail=self.head.prev
        tail.next=new_node
        new_node.prev=tail
        new_node.next=self.head
        self.head.prev=new_node
       
    def print_list(self):
        if self.head is None:
            return
        current=self.head
        while True:
            print(current.data,end="")
            current=current.next
            if current==self.head:
                return
        print()
        
if __name__=='__main__':
    cdlinkedlist=circulardoublylinkedlist()
    print("Circular Doubly linked list")
    cdlinkedlist.append(1)
    cdlinkedlist.append(3)
    cdlinkedlist.append(4)
    cdlinkedlist.append(6)
    cdlinkedlist.append(8)
    cdlinkedlist.print_list()

class Node:
    def __init__(self,data) -> None:
        self.data=data
        self.left=None
        self.right=None
class BinaryTree:
    def __init__(self,data) -> None:
        self.root=Node(data)
    def preorder(self,start,traversal):
        if start is None:
            return
        traversal.append(start.data)
        self.preorder(start.left,traversal)
        self.preorder(start.right,traversal)
        return traversal
    def inorder(self,start,traversal):
        if start is None:
            return
        
        self.inorder(start.left,traversal)
        traversal.append(start.data)
        self.inorder(start.right,traversal)
        return traversal
    def postorder(self,start,traversal):
        if start is None:
            return
        
        self.postorder(start.left,traversal)
        self.postorder(start.right,traversal)
        traversal.append(start.data)
        return traversal
    def levelordertraversal(self,start):
        if start is None:
            return
        queue=Queue()
        
        queue.Enqueue(start)
        arr=[]
        node=Node
        while len(queue.arr)>0:
             arr.append(queue.peek())
             
             node=queue.Dequeue()
             if node.left: # type: ignore
                queue.Enqueue(node.left) # type: ignore
             if node.right: # type: ignore
                queue.Enqueue(node.right) # type: ignore
        return arr

tree=BinaryTree(3)
print("Binary Tree")
tree.root.left=Node(4)
tree.root.left.left=Node(6)
tree.root.left.right=Node(7)
tree.root.right=Node(5)
tree.root.right.left=Node(8)
tree.root.right.right=Node(9)
print(tree.preorder(tree.root,[]))
print(tree.inorder(tree.root,[]))
print(tree.postorder(tree.root,[]))
print(tree.levelordertraversal(tree.root))
