#works for square and rectangular matrices
#TC: O(n*m) where n is the number of rows and m is the number of columns in the matrix
#SC: O(n*m) for the result matrix

class Solution:
    def transpose(self, matrix: list[list[int]]) -> list[list[int]]:
        n=len(matrix)
        m=len(matrix[0])
        res = []
        for j in range(m):
           row = []
           for i in range(n):
               row.append(matrix[i][j])
           res.append(row)
        return res
