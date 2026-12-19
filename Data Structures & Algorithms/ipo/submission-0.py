class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        maxheap=[]
        minheap=[]   

        for i in range(len(profits)):
            heapq.heappush(minheap,(capital[i],profits[i]))
            if w>=minheap[0][0]:
                cap,pro=heapq.heappop(minheap)
                heapq.heappush(maxheap,(-pro,cap))
            
        for i in range(len(minheap)):
            if w>=minheap[0][0]:
                cap,pro=heapq.heappop(minheap)
                heapq.heappush(maxheap,(-pro,cap))
        
        for i in range(k):
            if maxheap:
                pro,cap=heapq.heappop(maxheap)
                w+=(pro*-1)
            else:
                break
            while minheap and w>=minheap[0][0]:
                cap,pro=heapq.heappop(minheap)
                heapq.heappush(maxheap,(-pro,cap))
        

        return w