class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        seen=set()
        count=0
        ptr=0
        while ptr!=len(nums):
            if nums[ptr] not in seen:
                seen.add(nums[ptr])
                ptr+=1
            else:
                del nums[ptr]           
        return len(seen)