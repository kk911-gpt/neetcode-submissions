class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        result=[]
        board=[]
        
        for i in range(n):
            temp=[]
            for j in range(n):
                temp.append(".")
            board.append(temp)
        def issafe(row,col):
            for i in range(row):
                if board[i][col]=="Q":
                    return False
                
            i=row-1
            j=col-1

            while i>=0 and j>=0:
                if board[i][j]=="Q":
                    return False
                i-=1
                j-=1
            i=row-1
            j=col+1

            while i>=0 and j<n:
                if board[i][j]=="Q":
                    return False
                i-=1
                j+=1

            return True

        def backtrack(row):
            if row==n:
                answer=[]
                for r in board:
                    new_row=""
                    for element in r:
                        new_row+=element
                    answer.append(new_row)
                result.append(answer)
                return

            for col in range(n):

                if issafe(row,col):

                    board[row][col]="Q"
                    backtrack(row+1)
                    board[row][col]="."
        backtrack(0)
        return result