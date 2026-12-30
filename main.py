import numpy as np

board = np.zeros((3,3), dtype=int)



def print_board(b):
    symbols = {0: " ", 1: "X", -1: "O"}
    for r in range(3):
        row = " | ".join(symbols[val] for val in b[r])
        print(" " + row)
        if r < 2:
            print("---+---+---")
    print()

def check_winner(b):
    #  For colums(axis=1) and rows(axis=0).
    if 3 in np.sum(b,axis=1) or 3 in np.sum(b,axis=0):
        return 'X'
    if -3 in np.sum(b,axis=1) or -3 in np.sum(b,axis=0):
        return 'O'

    # For diagonally.
    if np.trace(b) == 3 or np.trace(np.fliplr(b)) == 3:
        return 'X'
    if np.trace(b) == -3 or np.trace(np.fliplr(b)) == -3:
        return 'O'

    # Draw case.
    if not 0 in b:
        return 'DRAW'

    return None  # If kuch bhi nhi chal paa raha hai return none -> Halaki aisa hoga nahi -> safe and side ke liye ki code error nhi de.


current = 1

print("Welcome to Tic tac tow")

print_board(board)

while True:

    if current == 1:
        player = 'X'
    else:
        player = 'O'

    # write under try and except to prevent error.
    try:
        row = int(input(player + " - Enter row (0,1,2)"))
        col = int(input(player + " - Enter column (0,1,2)"))

    except ValueError:
        print("Please enter numbers only \n")
        continue

    if row < 0 or row > 2 or col < 0 or col > 2:
        print("Row and Column must be (0,1,2) only")
        continue

    if board[row,col] != 0:
        print("Cell is already taken.")
        continue

    board[row,col] = current
    print_board(board)

    result = check_winner(board)

    if result is not None:
        if result == "DRAW":
            print("Oh! It's a draw.")
        else:
            print(result,"wins")

        break

    if current == 1:
        current = -1
    else:
        current = 1
