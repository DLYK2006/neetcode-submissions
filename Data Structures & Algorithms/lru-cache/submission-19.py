class Node:
    def __init__(self,key=0,value=0):
        self.key=key
        self.val=value
        self.next=None
        self.prev=None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity=capacity
        self.values={}
        self.most=Node()
        self.least=Node()
        self.most.prev=self.least
        self.least.next=self.most

    def get(self, key: int) -> int:
        if key in self.values:
            self.remove(self.values[key])
            self.add(self.values[key])
            return self.values[key].val
        else:
            return -1

    def put(self, key: int, value: int) -> None:
        if key not in self.values:
            self.values[key]=Node(key,value)
            self.add(self.values[key])
        else:
            self.values[key].val=value
            self.remove(self.values[key])
            self.add(self.values[key])
        if len(self.values)>self.capacity:
            temp=self.least.next
            self.remove(temp)
            del self.values[temp.key]
    
    def remove(self,node):
        right=node.next
        left=node.prev
        left.next=right
        right.prev=left
    
    def add(self,node):
        left=self.most.prev
        left.next=node
        self.most.prev=node
        node.prev=left
        node.next=self.most



