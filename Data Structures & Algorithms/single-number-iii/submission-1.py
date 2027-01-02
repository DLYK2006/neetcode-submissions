class Solution:
    def singleNumber(self, nums: List[int]) -> List[int]:
        
        result=[]

        temp=nums[0]

        for i in range(1,len(nums)):
            temp^=nums[i]
        
        diff=temp&-temp
        groupa=0
        groupb=0
        for i in nums:
            if i&diff!=0:
                groupa^=i
            else:
                groupb^=i
        
        return [groupa,groupb]

