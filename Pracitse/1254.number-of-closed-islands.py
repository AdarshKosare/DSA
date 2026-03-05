#
# @lc app=leetcode id=1254 lang=python3
#
# [1254] Number of Closed Islands
#

# @lc code=start
class Solution:
    def closedIsland(self, grid: List[List[int]]) -> int:
        rows,cols = len(grid), len(grid[0])

        def dfs(r, c):
            if (r < 0 or c< 0 or r >= rows or c >= cols or grid[r][c] == 1):
                return
            
            grid[r][c] = 1

            dfs(r+1, c)
            dfs(r-1, c)
            dfs(r, c+1)
            dfs(r, c-1)

        for r in range(rows):
            for c in [0, cols-1]:
                if grid[r][c] == 0:
                    dfs(r,c)

        for c in range(cols):
            for r in [0, rows-1]:
                if grid[r][c] == 0:
                    dfs(r,c)
            
        
        count = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    dfs(r,c)
                    count += 1
        return count

# @lc code=end

