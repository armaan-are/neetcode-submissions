class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        count = 0
        visited = set()
        for i in range(rows):
            for j in range(cols):
                if (i,j) not in visited and grid[i][j] == "1":
                    count +=1
                    self.dfs(grid, i, j, visited)
        return count

    def dfs(self, grid, row, col, visited):
        rows = len(grid)
        cols = len(grid[0])
        if row < 0 or row >= rows or col < 0 or col >= cols:
            return
        if (row, col) in visited:
            return
        if grid[row][col] == "0":
            return
        visited.add((row, col))
        self.dfs(grid, row + 1, col, visited)
        self.dfs(grid, row - 1, col, visited)
        self.dfs(grid, row, col + 1, visited)
        self.dfs(grid, row, col - 1, visited)