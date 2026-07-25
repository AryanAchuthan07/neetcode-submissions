class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        cols = {}
        for r in board:
            row = []
            for i in range(len(r)):
                if r[i] != ".":
                    row.append(r[i])
                    if i in cols:
                        cols[i] += [r[i]]
                    else:
                        cols[i] = [r[i]]
            if len(set(row)) != len(row):
                return False

        for col in cols.values():
            if len(set(col)) != len(col):
                return False
        def solve_boxes(x, y):
            if x >= len(board) or y >= len(board):
                return True

            vals = []
            for i in range(x, x+3):
                for j in range(y, y+3):
                    if board[i][j] != ".":
                        vals += board[i][j]
            
            return len(vals) == len(set(vals)) and solve_boxes(x,y+3) and solve_boxes(x+3, y)

        return solve_boxes(0,0)

        
        
                    