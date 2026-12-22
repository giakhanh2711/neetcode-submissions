class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rowSets = [set() for _ in range(9)]
        colSets = [set() for _ in range(9)]
        gridSets = [[set() for _ in range(3)] for _ in range(3)]

        for i in range(9):
            for j in range(9):
                n = board[i][j]
                if j in [2, 5]:
                    print("|", end="")
                if n in rowSets[i]:
                    return False
                if n in colSets[j]:
                    return False
                
                gridr, gridc = i // 3, j // 3
                if n in gridSets[gridr][gridc]:
                    return False

                if n != ".":
                    rowSets[i].add(n)
                    colSets[j].add(n)
                    gridSets[gridr][gridc].add(n)
        
        return True