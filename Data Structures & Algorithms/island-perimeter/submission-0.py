class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        seen = set()
        counts = 0
        lrow = len(grid[0])
        lcol = len(grid)

        isTop = set()
        isLeft = set()
        isRight = set()
        isBottom = set()

        for y in range(lcol):
            for x in range(lrow):
                if grid[y][x]==0:
                    continue
                if y==0 or grid[y-1][x]==0:
                    #print(f"({y, x} is Top)")
                    isTop.add((y,x))
                if y==lcol-1 or grid[y+1][x]==0:
                    #print(f"({y, x} is Bottom)")
                    isBottom.add((y,x))
                if x==0 or grid[y][x-1]==0:
                    #print(f"({y, x} is Left)")
                    isLeft.add((y,x))
                if x==lrow-1 or grid[y][x+1]==0:
                    #print(f"({y, x} is Right)")
                    isRight.add((y,x))
        return len(isTop)+len(isBottom)+len(isLeft)+len(isRight)

            