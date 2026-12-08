class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency={}
        heap=[]
        result=[]

        for i in nums:
            if i not in frequency:
                frequency[i]=0
            frequency[i]+=1
        
        for a,v in frequency.items():
            heapq.heappush(heap,(-v,a))
        
        for i in range(k):
            v,a=heapq.heappop(heap)
            result.append(a)
        
        
        return result