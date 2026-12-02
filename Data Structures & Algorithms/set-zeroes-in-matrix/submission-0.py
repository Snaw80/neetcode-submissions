class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        len_column = len(matrix)
        len_row = len(matrix[0])
        col = [False] * len_column
        row = [False] * len_row

        for m in range(len_column):
            for n in range(len_row):
                if not matrix[m][n]:
                    col[m] = True
                    row[n] = True
        
        for c in range(len_column):
            if col[c]:
                matrix[c] = [0] * len_row
        
        for r in range(len_row):
            if row[r]:
                for i in range(len_column):
                    matrix[i][r] = 0
        
