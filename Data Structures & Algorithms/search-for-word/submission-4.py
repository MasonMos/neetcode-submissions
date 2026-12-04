class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:

        def search(i, j, index):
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

            right = search(i + 1, j, index + 1)
            left = search(i - 1, j, index + 1)
            up = search(i, j + 1, index + 1)
            down = search(i, j - 1, index + 1)

            board[i][j] = temp

            return right or left or up or down
        
        for i in range(len(board)):
            for j in range(len(board[i])):
                    if search(i, j, 0):
                        return True
        
        return False

            

            
