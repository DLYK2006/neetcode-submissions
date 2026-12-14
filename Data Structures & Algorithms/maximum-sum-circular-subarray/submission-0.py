class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        
        minimum=[0]*len(nums)
        maximum=[0]*len(nums)

        for i in range(len(nums)):
            
            maximum[i]=max(nums[i],nums[i]+maximum[i-1])
            minimum[i]=min(nums[i],nums[i]+minimum[i-1])

        maxlinear=max(maximum)
        minlinear=min(minimum)

        if maxlinear<0:
            return maxlinear
        else:
            return max(maxlinear,sum(nums)-minlinear)