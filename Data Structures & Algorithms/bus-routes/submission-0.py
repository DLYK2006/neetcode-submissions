class Solution:
    def numBusesToDestination(self, routes: List[List[int]], source: int, target: int) -> int:
        connections=defaultdict(list)

        for i in range(len(routes)):
            for m in range(len(routes[i])):
                connections[routes[i][m]].append(i)

        if source==target:
            return 0

        queue=deque()
        queue.append(source)
        seen=set()
        count=0
        seenroutes=set()
        while queue:
            count+=1
            for _ in range(len(queue)):
                curr=queue.popleft()
                for routeid in connections[curr]:
                    if routeid in seenroutes:
                        continue
                    seenroutes.add(routeid)
                    for nextstops in routes[routeid]:
                        if nextstops==target:
                            return count
                        if nextstops not in seen:
                            seen.add(nextstops)
                            queue.append(nextstops)
        return -1
                    

        
        print(count)



