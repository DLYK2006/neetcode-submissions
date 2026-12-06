class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:    
    
        def checkrow(board):
            for i in range(len(board)):
                seen=set()
                for m in range(len(board[i])):
                    if board[i][m]==".":
                        continue
                    if board[i][m] not in seen:
                        seen.add(board[i][m])
                    else:
                        return False
            return True

        
        def checkcolumn(board):
            for i in range(len(board[0])):
                seen=set()
                for m in range(len(board)):
                    if board[m][i]==".":
                        continue
                    if board[m][i] not in seen:
                        seen.add(board[m][i])
                    else:
                        return False
            return True
        
        def checkbox(board):
            for sq in range(9):
                seen=set()
                row=(sq//3)*3
                col=(sq%3)*3
            
                for i in range(9):
                    r=row+(i//3)
                    c=col+(i%3)
                    if board[r][c]==".":
                        continue
                    if board[r][c] not in seen:
                        seen.add(board[r][c])
                    else:
                        return False
            return True
        
        return checkrow(board) and checkcolumn(board) and checkbox(board)