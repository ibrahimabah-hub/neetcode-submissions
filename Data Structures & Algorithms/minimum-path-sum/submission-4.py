class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        
        dp = {}

        lrow = len(grid[0])
        lcol = len(grid)
        
        dp[(lcol-1, lrow-1)] = grid[lcol-1][lrow-1]
        seen = set()
        def dfs(y,x):
            if (y,x) in seen or (y,x) in dp:
                return dp[(y,x)]
            seen.add((y,x))

            if y+1 in range(lcol) and (y+1, x) not in dp:
                dp[y+1, x] = dfs(y+1, x)
            if x+1 in range(lrow) and (y, x+1) not in dp:
                dp[(y,x+1)] = dfs(y, x+1)
            
            if y+1 in range(lcol) and x+1 in range(lrow):
                dp[(y,x)] = grid[y][x] + min(dp[y+1, x], dp[(y,x+1)])
            elif y+1 in range(lcol):
                dp[(y,x)] = grid[y][x] + dp[y+1, x]
            else:
                dp[(y,x)] = grid[y][x] + dp[y, x+1]

            return dp[(y,x)]

        return dfs(0,0)