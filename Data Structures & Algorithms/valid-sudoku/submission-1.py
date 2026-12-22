class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        def checkRow(r):
            row = board[r]
            s = set()
            for n in row:
                if n in s:
                    return False
                if n != '.':
                    s.add(n)
            return True
        
        def checkCol(c):
            col = [board[r][c] for r in range(len(board))]
            s = set()
            for n in col:
                if n in s:
                    return False
                if n != '.':
                    s.add(n)
            return True
        
        def checkBox(sr, sc):
            s = set()
            for i in range(sr, sr+3):
                for j in range(sc, sc + 3):
                    c = board[i][j]
                    if c in s:
                        return False
                    if c != '.':
                        s.add(c)
            
            return True

        for i in range(9):
            if not checkRow(i):
                return False
            if not checkCol(i):
                return False
        
        for i in range(0, 9, 3):
            for j in range(0, 9, 3):
                if not checkBox(i, j):
                    return False
        
        return True