class TimeMap:

    def __init__(self):
        self.hashmap={}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.hashmap:
            self.hashmap[key]=[]
        self.hashmap[key].append((timestamp,value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.hashmap:
            return ""
        left=0
        right=len(self.hashmap[key])-1
        while right>=left:
            mid=(right+left)//2
            if self.hashmap[key][mid][0]==timestamp:
                return self.hashmap[key][mid][1]
            if self.hashmap[key][mid][0]>timestamp:
                right=mid-1
            else:
                left=mid+1
        if right>=0:
            return self.hashmap[key][right][1]
        return ""


