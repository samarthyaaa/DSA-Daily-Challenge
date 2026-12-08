class Node:
    def __init__(self,val):
        self.val=val
        self.prev=None
        self.next=None

class MyLinkedList:
    def __init__(self):
        self.head=None

    def get(self,index):
        temp=self.head
        for i in range(index):
            if temp==None:
                return -1
            temp=temp.next
        if temp==None:
            return -1
        return temp.val

    def addAtHead(self,val):
        new=Node(val)
        if self.head:
            new.next=self.head
            self.head.prev=new
        self.head=new

    def addAtTail(self,val):
        new=Node(val)
        if self.head==None:
            self.head=new
            return
        temp=self.head
        while temp.next:
            temp=temp.next
        temp.next=new
        new.prev=temp

    def addAtIndex(self,index,val):
        if index==0:
            self.addAtHead(val)
            return
        temp=self.head
        for i in range(index-1):
            if temp==None:
                return
            temp=temp.next
        if temp==None:
            return
        new=Node(val)
        new.next=temp.next
        new.prev=temp
        if temp.next:
            temp.next.prev=new
        temp.next=new

    def deleteAtIndex(self,index):
        if index==0:
            if self.head:
                self.head=self.head.next
                if self.head:
                    self.head.prev=None
            return
        temp=self.head
        for i in range(index):
            if temp==None:
                return
            temp=temp.next
        if temp==None:
            return
        temp.prev.next=temp.next
        if temp.next:
            temp.next.prev=temp.prev
