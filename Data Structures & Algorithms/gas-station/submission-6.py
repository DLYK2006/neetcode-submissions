class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:

        if sum(gas)<sum(cost):
            return -1
        
        result=0
        total=0

        for i in range(len(gas)):
            total+=gas[i]-cost[i]
            if total<0:
                total=0
                result=i+1
        
        if result<=len(gas) and result>=0:
            return result
        else:
            return -1
