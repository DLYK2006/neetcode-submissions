class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        left=max(nums)
        right=sum(nums)


        def split(limit):
            groups=1
            current=0
            for num in nums:
                if current+num>limit:
                    groups+=1
                    current=num
                else:
                    current+=num
            return groups<=k    
        
        while right>left:
            mid=left+(right-left)//2
            if split(mid):
                right=mid
            else:
                left=mid+1
        
        return left