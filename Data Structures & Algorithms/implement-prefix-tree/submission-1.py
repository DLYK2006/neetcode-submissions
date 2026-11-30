class Node:
    def __init__(self):
        self.hashmap={}
        self.flag=False

class PrefixTree:

    def __init__(self):
        self.root=Node()

    def insert(self, word: str) -> None:
        curr=self.root
        for i in word:
            if i not in curr.hashmap:
                curr.hashmap[i]=Node()
            curr=curr.hashmap[i]
        curr.flag=True

    def search(self, word: str) -> bool:
        curr=self.root
        for i in word:
            if i not in curr.hashmap:
                return False
            curr=curr.hashmap[i]
        return curr.flag

    def startsWith(self, prefix: str) -> bool:
        curr=self.root
        for i in prefix:
            if i not in curr.hashmap:
                return False
            curr=curr.hashmap[i]
        return True
        