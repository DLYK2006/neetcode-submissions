class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        if not nums:
            return 0
        read=1
        write=1

        for read in range(len(nums)):
            if nums[read]==nums[write-1]:
                continue
            else:
                nums[write]=nums[read]
                write+=1
        
        return write