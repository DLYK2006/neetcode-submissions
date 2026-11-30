class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        counter=0
        
        def dfs(x,y):
            directions=[(0,1),(0,-1),(1,0),(-1,0)]
            for dx,dy in directions:
                nx=dx+x
                ny=dy+y
                if 0<=nx<len(grid) and 0<=ny<len(grid[nx]) and grid[nx][ny]=="1":
                    grid[nx][ny]="0"
                    dfs(nx,ny)

        for i in range(len(grid)):
            for m in range(len(grid[i])):
                if grid[i][m]=="1":
                    dfs(i,m)
                    counter+=1

        return (counter)