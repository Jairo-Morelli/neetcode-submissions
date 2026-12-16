class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        hash1 = dict() ## for columns
        hash2 = dict(tuple()) ## for grid
        hash2 = dict() ## for rows

        for i in range(len(board)):

            
            iterator= 0

            for j in range(len(board)):
                ''''
                I think the logic here should be like at this value, what coordinate it is at. 

                So [[i][j]] is the key, and then it should return a value. of the actual value of index [i][j] 
                '''
                ### columns
                if board[j][i] not in hash1.get(i,set()) and board[j][i] !=".":
                    hash1[i] = hash1.get(i,set()) | {board[j][i]}
                elif board[j][i] == ".":
                    pass
                else:
                    return False
                ### rows
                if board[i][j] not in hash2.get(i,set()) and board[i][j] !=".":
                    hash2[i] = hash2.get(i,set()) | {board[i][j]}
                elif board[i][j] == ".":
                    pass
                else:
                    return False
                
                ##boxes
                sub_Box_Valuex,sub_Box_Valuey = i//3, j//3 # TODO: Explain the math behind this
                sub_Box = [sub_Box_Valuex, sub_Box_Valuey] # example of: subbox [1,1] second column, second row, the middle
                sub_Box = tuple(sub_Box)

                #print("Sub_Box value:", sub_Box)
                #print("coordinate: ", i,",",j)
                #print("coordinate value:",board[i][j])
                #print("coordinates: ", i,",",j)

                if board[i][j] not in hash2.get(sub_Box,set()) and board[i][j] != ".": 
                    hash2[sub_Box] = hash2.get(sub_Box, set()) | {board[i][j]} 
                elif board[i][j] == ".":
                    pass
                else:
                    return False

              
               
           

        return True 
        
                
