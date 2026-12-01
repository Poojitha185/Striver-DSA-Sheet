#TC: O(n^2) where n is the number of rows in the matrix
#SC: O(1) as we are not using any extra space

#Inplace rotation of a square matrix by 90 degrees clockwise
#Firsty transpose the matrix and then reverse each row
#We use square matrix transpose method to transpose the matrix in place

class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        n=len(matrix)
        for i in range(len(matrix)):
            for j in range(i+1,len(matrix)):
                matrix[i][j],matrix[j][i]=matrix[j][i],matrix[i][j]
        for i in range(len(matrix)):
            for j in range(len(matrix[0])//2):
                matrix[i][j],matrix[i][n-j-1]=matrix[i][n-j-1],matrix[i][j]

