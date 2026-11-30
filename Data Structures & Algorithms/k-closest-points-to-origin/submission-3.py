import math

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap=[]
        result=[]

        for x,y in points:
            distance=math.sqrt((x-0)**2+(y-0)**2)
            heapq.heappush(heap,(distance,(x,y)))
        
        for i in range(k):
            distance,(x,y)=heapq.heappop(heap)
            coords=list((x,y))
            result.append(coords)
        
        return (result)
