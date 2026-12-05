class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        deadends=set(deadends)
        visited=set()
        queue=deque()

        if "0000" in deadends:
            return -1

        queue.append("0000")
        visited.add("0000")
        
        count=0
        while queue:
            for m in range(len(queue)):
                temp=queue.popleft()
                if temp==target:
                    return count
                if temp in deadends:
                    return -1
                curr=list(temp)
                for idx in range(len(curr)):
                    original=curr[idx]
                    digit=int(original)
                    for i in (1,-1):
                        spinned=str((i+digit)%10)
                        curr[idx]=spinned
                        temp2="".join(curr)
                        if temp2 in deadends or temp2 in visited:
                            continue
                        queue.append(temp2)
                        visited.add(temp2)
                    curr[idx]=original
            count+=1

        return -1