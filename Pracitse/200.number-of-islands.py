#
# @lc app=leetcode id=200 lang=python3
#
# [200] Number of Islands
#

# @lc code=start
from collections import deque
class Solution:

    def dfs(self,i, j, grid, visited, rows, cols):
        if(i < 0 or j < 0 or i >= rows or j >= cols or grid[i][j] == "0" or (i, j) in visited):
            return
        
        visited.add((i,j))
        
        self.dfs(i+1,j,grid, visited,rows,cols)
        self.dfs(i-1,j,grid, visited,rows,cols)
        self.dfs(i,j+1,grid, visited,rows,cols)
        self.dfs(i,j-1,grid, visited, rows,cols)


    def numIslands(self, grid: List[List[str]]) -> int:
        # if not grid:
        #     return 0
        
        # rows = len(grid)
        # cols = len(grid[0])
        # visited = set()
        # islands = 0

        # for i in range(rows):
        #     for j in range(cols):
        #         if grid[i][j] == "1" and (i ,j) not in visited:
        #             self.dfs(i, j, grid, visited, rows, cols)
        #             islands+=1

        # return islands

        rows, cols = len(grid), len(grid[0])
        visited = set()

        cnt = 0

        dirs = [(0,1),(0,-1),(1,0),(-1,0)]

        def bfs(sr,sc):
            q = deque([(sr,sc)])
            visited.add((sr,sc))

            while q:
                r, c = q.popleft()

                for dr, dc in dirs:
                    nr, nc = r+dr ,c+dc

                    if 0<=nr <rows and 0<=nc<cols and grid[nr][nc] == "1" and (nr, nc) not in visited:
                        visited.add((nr,nc))
                        q.append((nr,nc))

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == '1' and ((r,c)) not in visited:
                    bfs(r,c)
                    cnt += 1

        return cnt
    


        
# @lc code=end

