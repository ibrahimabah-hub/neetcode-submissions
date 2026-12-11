class Solution:
    def numEnclaves(self, grid: List[List[int]]) -> int:
        lcol = len(grid)
        lrow = len(grid[0])
        safe = set()
        count = 0

        def dfs(y,x):
            if (y,x) in safe:
                return
            safe.add((y,x))
            #print(f"{y}{x} safe")

            ds = [(0,1), (0,-1), (1,0), (-1, 0)]

            for d in ds:
                r, c = x+d[1], y+d[0]
                if c in range(lcol) and r in range(lrow) and (c,r) not in safe and grid[c][r]==1:
                    dfs(c,r)

            return

        for x in range(lrow):
            for y in range(lcol):
                count+=grid[y][x]
                if grid[y][x]==1 and (y==0 or y==lcol-1 or x==0 or x==lrow-1) and (y,x) not in safe:
                    dfs(y,x)
        print(len(safe))
        return count-len(safe)
        