class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        row = len(grid)
        col = len(grid[0])
        visited = set()

        def dfs(i, j):
            if i >= row or j >= col or i < 0 or j < 0 or grid[i][j] == 0:
                return 1
            if (i, j) in visited:
                return 0
            
            visited.add((i, j))
            perimeter = dfs(i + 1, j)
            perimeter += dfs(i, j+1)
            perimeter += dfs(i-1, j)
            perimeter += dfs(i, j-1)

            return perimeter

        for i in range(row):
            for j in range(col):
                if grid[i][j] == 1:
                    return dfs(i, j)
        return 0
        