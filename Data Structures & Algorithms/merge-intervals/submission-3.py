class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals = sorted(intervals)
        result = []
        i=0
    
        while i<len(intervals):
            start, end = intervals[i] 
            while i<len(intervals)-1 and intervals[i+1][0]<=end:
                end=max(intervals[i+1][1],end)
                i+=1
            woah=list((start,end))
            result.append(woah)
            i+=1
                

        return(result)