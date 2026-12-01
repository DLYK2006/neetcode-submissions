class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack=[]
        result=[0]*len(temperatures)
        
        for i in range(len(temperatures)):
            if i==0:
                stack.append(i)
                continue
            while stack and temperatures[i]>temperatures[stack[-1]]:
                popped=stack.pop() 
                result[popped]=i-popped
            else:
                stack.append(i)

        return (result)