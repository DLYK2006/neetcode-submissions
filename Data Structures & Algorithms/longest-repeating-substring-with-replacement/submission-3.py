class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left=0
        right=0
        maximum=0
        frequencies=defaultdict(int)

        while right>=left and right<len(s):
            frequencies[s[right]]+=1
            temp=max(frequencies.values())
            while (right-left+1)-temp>k:
                frequencies[s[left]]-=1
                left+=1
            maximum=max(right-left+1,maximum)
            right+=1

        return (maximum)