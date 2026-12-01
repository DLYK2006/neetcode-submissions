class Solution:
    def assignTasks(self, servers: List[int], tasks: List[int]) -> List[int]:

        heap=[]
        result=[0]*len(tasks)

        for i in range(len(servers)):
            heapq.heappush(heap,(servers[i],i))
        
        i=0
        time=0
        cooldown=[]
        for i,duration in enumerate(tasks):
            if time<i:
                time=i
            while cooldown and cooldown[0][0]<=time:
                time,load,serverindex=heapq.heappop(cooldown)
                heapq.heappush(heap,(load,serverindex))
            if len(heap)==0:
                time=cooldown[0][0]
                while cooldown and cooldown[0][0]<=time:
                    time,load,serverindex=heapq.heappop(cooldown)
                    heapq.heappush(heap,(load,serverindex))
            load,serverindex=heapq.heappop(heap)
            result[i]=serverindex
            heapq.heappush(cooldown,(time+duration,load,serverindex))
        return (result)

        pass
