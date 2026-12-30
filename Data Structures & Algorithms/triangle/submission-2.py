class Solution:
    def minimumTotal(self, triangle: List[List[int]]) -> int:
        
        cache={}

        def dfs(i,j):
            if i==len(triangle)-1:
                return triangle[i][j]
            if (i,j) in cache:
                return cache[(i,j)]

            left=dfs(i+1,j)
            right=dfs(i+1,j+1)
            cache[(i,j)]=min(left,right)+triangle[i][j]
            return cache[(i,j)]
        return dfs(0,0)



