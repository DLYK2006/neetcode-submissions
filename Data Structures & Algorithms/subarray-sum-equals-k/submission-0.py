class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        
        prefix=defaultdict(int)
        prefix[0]+=1
        count=0
        sums=[0]*len(nums)
        sums[0]=nums[0]
        for i in range(1,len(nums)):
            sums[i]=nums[i]+sums[i-1]

        for i in range(len(nums)):
            temp=sums[i]-k
            if temp in prefix:
                count+=prefix[temp]
            prefix[sums[i]]+=1

        return count
        