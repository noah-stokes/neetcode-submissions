class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        
        def search(i, j, index):
            if index == len(word):
                return True

            if i < 0 or i >= len(board):
                return False
            if j < 0 or j >= len(board[0]):
                return False
            if board[i][j] != word[index]:
                return False
            
            temp = board[i][j]
            board[i][j] = "#"
            
            directions = [(1,0), (-1,0), (0,1), (0,-1)]
            for x, y in directions:
                row, col = x + i, y + j
                if search(row, col, index + 1):
                    return True
            
            board[i][j] = temp

 
        for i in range(len(board)):
            for j in range(len(board[0])):
                if search(i, j, 0):
                    return True
        
        return False
