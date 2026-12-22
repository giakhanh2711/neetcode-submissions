class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rowSets = [set() for _ in range(9)]
        colSets = [set() for _ in range(9)]
        gridSets = [[set() for _ in range(3)] for _ in range(3)]

        for i in range(9):
            for j in range(9):
                n = board[i][j]
                gridr, gridc = i // 3, j // 3
                
                if n in rowSets[i] or n in colSets[j] \
                    or n in gridSets[gridr][gridc]:
                    return False
                
                if n != ".":
                    rowSets[i].add(n)
                    colSets[j].add(n)
                    gridSets[gridr][gridc].add(n)
        
        return True