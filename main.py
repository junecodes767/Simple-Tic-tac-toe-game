


start =True

#Player Symbols
player_1_symbol = input("Please enter your symbol to play (Player One) :")
player_2_symbol = input("Please enter your symbol to play (Player Two) :")

#Player Scores
player_1_score = 0
player_2_score = 0

#players
player_1 = (player_1_score,player_1_symbol)
player_2 = (player_2_score,player_2_symbol)

#tic tac toe board
board = [
        ['*', '*', '*'],
        ['*', '*', '*'],
        ['*', '*', '*']
    ]

def display_board():
    """Displays the board in the terminal """
    for row in board:
        for value in row:
            print(value,end=" ")
        print()
    
def enter_coordinates(row,col,player_symbol):
    """ Enters values into the board"""
    board[int(row)][int(col)] = player_symbol
    return "Answer Entered"


def is_empty(row,col):
    """Checks if the postion where the players wants to place the symbol"""
    """ Can be placed there"""
    
    if board[int(row)][int(col)]=='*':
        return True
    else:
        return False
    
def who_won():
# first row
    if board[0][0] == player_1[1] and board[0][1]== player_1[1] and board[0][2] ==player_1[1]:
        print("player one wins")
        return False
        
    if board[0][0] == player_2[1] and board[0][1]== player_2[1] and board[0][2] ==player_2[1]:
        print("player two wins")
        return False
    # second row
    if board[1][0] == player_1[1] and board[1][1]== player_1[1] and board[1][2] ==player_1[1]:
        print("player one wins")
        return False
    if board[1][0] == player_2[1] and board[1][1]== player_2[1] and board[1][2] ==player_2[1]:
        print("player two wins")
        return False

    # third row 
    if board[2][0] == player_1[1] and board[2][1]== player_1[1] and board[2][2] ==player_1[1]:
        print("player one wins")
        return False
    if board[2][0] == player_2[1] and board[2][1]== player_2[1] and board[2][2] ==player_2[1]:
        print("player two wins")
        return False
        
    # first column
    if board[0][0] == player_1[1] and board[1][0]== player_1[1] and board[2][0] ==player_1[1]:
        print("player one wins")
        return False
    if board[0][0] == player_2[1] and board[1][0]== player_2[1] and board[2][0] ==player_2[1]:
        print("player two wins")
        return False

    # Second column
    if board[0][1] == player_1[1] and board[1][1]== player_1[1] and board[2][1] ==player_1[1]:
        print("player one wins")
        return False
    if board[0][1] == player_2[1] and board[1][1]== player_2[1] and board[2][2] ==player_2[1]:
        print("player two wins")
        return False
    # third coulmn
    if board[0][2] == player_1[1] and board[1][2]== player_1[1] and board[2][2] ==player_1[1]:
        print("player one wins")
        return False
    if board[0][2] == player_2[1] and board[1][2]== player_2[1] and board[2][2] ==player_2[1]:
        print("player two wins")
        return False
        
    # cris cross
    if board[0][0] == player_1[1] and board[1][1]== player_1[1] and board[2][2] ==player_1[1]:
        print("player one wins")
        return False
    if board[0][0] == player_2[1] and board[1][1]== player_2[1] and board[2][2] ==player_2[1]:
        print("player two wins")
        return False
        
    if board[0][2] == player_1[1] and board[1][1]== player_1[1] and board[2][0] ==player_1[1]:
        print("player one wins")
        return False
    if board[0][2] == player_2[1] and board[1][1]== player_2[1] and board[2][0] ==player_2[1]:
        print("player two wins")
        return False
while start:
    
    # display board
    display_board()
    who_won()
    if who_won() == False:
        break
    
    # ask player 1 to enter a postion
    print("Player One's Turn")
    row = input(" Please Enter the row of the board youd like it to be entered into:")
    col = input(" Please Enter the column of the board youd like it to be entered into:")

    
    #Checks to see Whether the the place on the board is available
    if is_empty(row,col):
        enter_coordinates(row,col,player_symbol=player_1[1]) # enter the values
        display_board() # display board
        who_won()
        if who_won() == False:
            break
        
                   # ask player 1 to enter a postion
        

        
    else:
        #re ask player to input the right coordinates
        print('\n')
        print("******************************************************************")
        print("You can't place your symbol there. Please enter another coordinate!")
        continue
            
    print("Player Two's Turn")
    row = input(" Please Enter the row of the board youd like it to be entered into:")
    col = input(" Please Enter the column of the board youd like it to be entered into:")
    while not is_empty(row,col):
        
        print('\n')
        print("******************************************************************")
        print("You can't place your symbol there. Please enter another coordinate!")
        display_board()
        row = input(" Please Enter the row of the board youd like it to be entered into:")
        col = input(" Please Enter the column of the board youd like it to be entered into:")
        
    enter_coordinates(row,col,player_symbol=player_2[1]) # enter the values

    
        
    