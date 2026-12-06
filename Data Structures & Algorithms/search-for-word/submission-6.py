class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        
        def dfs(i, j, index):
            if index == len(word):
                return True
            if i < 0 or j < 0:
                return False
            if i > len(board) - 1 or j > len(board[i]) - 1:
                return False
            if board[i][j] != word[index]:
                return False

            temp = board[i][j]
            board[i][j] = "0"

            up = dfs(i - 1, j, index + 1)
            down = dfs(i + 1, j, index + 1)
            right = dfs(i, j + 1, index + 1)
            left = dfs(i, j - 1, index + 1)

            board[i][j] = temp

            return up or down or right or left
        
        for i in range(len(board)):
            for j in range(len(board[i])):
                if dfs(i, j, 0):
                    return True
        
        return False
        
        


        
