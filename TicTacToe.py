from random import randrange

position_dict = { # each number has its own special position
    1 : (0,0), 2 : (0,1), 3 : (0,2),
    4 : (1,0), 5 : (1,1), 6 : (1,2),
    7 : (2,0), 8 : (2,1), 9 : (2,2),
}

def display_board(board): 
    for i in range(3):
        print("+", "+", "+", "+", "+", "+", "+", sep="-------")
        print("|", "|", "|", "|", sep="               ")
        print("|",board[i][0] , "|",board[i][1] ,"|",board[i][2] ,"|", sep="       ")
        print("|", "|", "|", "|", sep="               ")
    print("+", "+", "+", "+", "+", "+", "+", sep="-------")

def enter_move(board):
    while True:
        move = int(input("Enter the number to make your move: "))

        if move not in position_dict:
            print("Invalid input! Please enter a number between 1 and 9.")
            continue

        row, col = position_dict[move]
        if board[row][col] != 'X' and board[row][col] != 'O':
            board[row][col] = 'O'
            break
        else:
            print("This position is already taken! Please enter a new position.")

def make_list_of_free_fields(board):
    free_squares = []
    for row in range(3):
        for col in range(3):
            if board[row][col] != 'X' and board[row][col] != 'O':
                free_squares.append((row,col))
    return free_squares

def victory_for(board, sign):
    winning_lines = [
        #horizontal lines
        [(0,0),(0,1),(0,2)],
        [(1,0),(1,1),(1,2)],
        [(2,0),(2,1),(2,2)],

        #vertical lines
        [(0,0),(1,0),(2,0)],
        [(0,1),(1,1),(2,1)],
        [(0,2),(1,2),(2,2)],

        #diagonal lines
        [(0,0),(1,1),(2,2)],
        [(0,2),(1,1),(2,0)],
    ]
    for line in winning_lines:
        l1, l2, l3 = line
        if board[l1[0]][l1[1]] == sign and board[l2[0]][l2[1]] == sign and board[l3[0]][l3[1]] == sign:
            return True
        
    return False



def draw_move(board):
    while True:
        print("Computer is making a move!")
        computer_choice = randrange(1,10)
        print("Computer chose position ",computer_choice)
        row, col = position_dict[computer_choice]
        if board[row][col] != 'X' and board[row][col] != 'O':
            board[row][col] = 'X'
            break
        else:
            print("Position taken! Making a new move")

Values = [[1,2,3], [4,5,6], [7,8,9]]

print(""," Welcome to a game of Tictactoe! ", " ", sep ="********", end = "\n")
display_board(Values)
print("Computer goes first: ")
Values = [[1,2,3], [4,'X',6], [7,8,9]]
display_board(Values)
while True:
    enter_move(Values)
    display_board(Values)
    
    if victory_for(Values, 'O'):
        print("Congratulations! You won!!")
        break

    if len(make_list_of_free_fields(Values)) == 0:
        print("So close!!! Sorry it was a draw :( )")
        break
    
    draw_move(Values)
    display_board(Values)

    if victory_for(Values, 'X'):
        print("Sorry! You lose :( )")
        break

    if len(make_list_of_free_fields(Values)) == 0:
        print("So close!!! It was a draw...)")
        break