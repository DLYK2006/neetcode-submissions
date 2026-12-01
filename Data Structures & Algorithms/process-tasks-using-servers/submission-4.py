class Solution:
    def assignTasks(self, servers: List[int], tasks: List[int]) -> List[int]:
        heap=[]
        cooldown=[]
        result=[0]*len(tasks)

        for i in range(len(servers)):
            heapq.heappush(heap,(servers[i],i))
        
        time=0
        for i,duration in enumerate(tasks):
            time=max(i,time)
            while cooldown and cooldown[0][0]==time:
                done,load,serverindex=heapq.heappop(cooldown)
                heapq.heappush(heap,(load,serverindex))
            
            if not heap:
                time=cooldown[0][0]
                while cooldown and cooldown[0][0]==time:
                    done,load,serverindex=heapq.heappop(cooldown)
                    heapq.heappush(heap,(load,serverindex))
            load,serverindex=heapq.heappop(heap)
            result[i]=serverindex
            heapq.heappush(cooldown,(time+duration,load,serverindex))

        return result
        pass
