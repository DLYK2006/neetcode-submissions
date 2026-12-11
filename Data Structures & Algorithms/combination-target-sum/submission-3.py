class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result=[]
        temp=[]

        def helper(i,currsum):
            if currsum==target:
                result.append(temp.copy())
                return
            if currsum>target or i==len(nums):
                return

            temp.append(nums[i])
            helper(i,currsum+nums[i])
            temp.pop()
            helper(i+1,currsum)
        
        helper(0,0)

        return result

