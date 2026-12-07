class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows = len(board)
        cols = len(board[0])
        visited = set()

        def dfs(row, col, i):
            if board[row][col] != word[i]:
                return False
            if i == len(word)-1:
                return True

            if row + 1 < rows and i + 1 < len(word):
                if (row+1, col) not in visited:
                    visited.add((row+1, col))
                    if dfs(row+1, col, i+1):
                        return True
                    visited.remove((row+1, col))

            if row - 1 >= 0 and i + 1< len(word):
                if (row-1, col) not in visited:
                    visited.add((row-1, col))
                    if dfs(row-1, col, i+1):
                        return True
                    visited.remove((row-1, col))

            if col + 1 < cols and i + 1 < len(word):
                if (row, col+1) not in visited:
                    visited.add((row, col+1))
                    if dfs(row, col + 1, i+1):
                        return True
                    visited.remove((row, col +1))

            if col - 1 >= 0 and i + 1< len(word):
                if (row, col-1) not in visited:
                    visited.add((row, col-1))
                    if dfs(row, col-1, i+1):
                        return True
                    visited.remove((row, col - 1))
            return False

        for i in range(len(board)):
            for j in range(len(board[0])):
                visited.add((i, j))
                if dfs(i, j, 0):
                    return True
                visited.remove((i, j))
        return False
        
