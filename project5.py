# Yana Sen and Talah Waleed Almogren
# The board is a 2D list, a list of 6 rows, and each row is a list of 6 spots.
# board[2][3] means row 2, column 3.


# FEAUTURE #1: the game board (Talah)
import random

SIZE = 6    # the board is 6 by 6
MINES = 6   # number of mines


def make_board():
    # new 6x6 board
    board = []
    for r in range(SIZE):
        row = []
        for c in range(SIZE):
            row.append({"mine": False, "count": 0, "open": False})
        board.append(row)
    return board


def add_mines(board):
    # changes the board by putting mines in random spots
    placed = 0
    while placed < MINES:
        r = random.randint(0, SIZE - 1)
        c = random.randint(0, SIZE - 1)
        if not board[r][c]["mine"]:
            board[r][c]["mine"] = True
            placed += 1


def show_board(board):
    # prints the board, shows closed spots with a # and mines show *, and open spots show their numbers
    print("  0 1 2 3 4 5")
    for r in range(SIZE):
        line = str(r) + " "
        for c in range(SIZE):
            spot = board[r][c]
            if not spot["open"]:
                line += "# "
            elif spot["mine"]:
                line += "* "
            else:
                line += str(spot["count"]) + " "
        print(line)


def get_move():
    # Asks the player for a row and column like: 2 3
    # Keeps asking until both are numbers from 0-5.
    # Returns the row and the column.
    while True:
        move = input("Pick a spot (row col): ").split()
        if len(move) == 2 and move[0].isdigit() and move[1].isdigit():
            r = int(move[0])
            c = int(move[1])
            if r < SIZE and c < SIZE:
                return r, c
        print("Type two numbers from 0 to 5, like: 2 3")


# FEAUTURE #2: counting mines, opening spots, win/lose + text (Yana Sen)

def count_mines(board):
    # counts how many of the 8 spots around it have a mine and saves number under "count"
    for r in range(SIZE):
        for c in range(SIZE):
            total = 0
            # look at the row above, the same row, and the row below
            for nr in range(r - 1, r + 2):
                # look at the column to the left, the same column, and the right
                for nc in range(c - 1, c + 2):
                    # skip spots that are off the edge of the board
                    if nr >= 0 and nr < SIZE and nc >= 0 and nc < SIZE:
                        if board[nr][nc]["mine"]:
                            total += 1
            board[r][c]["count"] = total


def open_spot(board, r, c):
    # Opens the spot and if spots count is 0 it also opens all the spots around it 
    if r < 0 or r >= SIZE or c < 0 or c >= SIZE:
        return
    # Stop if the spot is already open or has a mine
    if board[r][c]["open"] or board[r][c]["mine"]:
        return
    board[r][c]["open"] = True
    # If no mines are touching this spot...open the spots around it too
    if board[r][c]["count"] == 0:
        for nr in range(r - 1, r + 2):
            for nc in range(c - 1, c + 2):
                open_spot(board, nr, nc)


def show_mines(board):
    # opens every mine so the player can see where they were when game ends
    for r in range(SIZE):
        for c in range(SIZE):
            if board[r][c]["mine"]:
                board[r][c]["open"] = True


def check_win(board):
    # Returns True if every spot without a mine is open, and False if not.
    for r in range(SIZE):
        for c in range(SIZE):
            if not board[r][c]["mine"] and not board[r][c]["open"]:
                return False
    return True


def play_game():
    board = make_board()
    add_mines(board)
    count_mines(board)

    print("=============================")
    print("  Welcome to Minesweeper :)")
    print("=============================")
    print("There are " + str(MINES) + " mines hidden on a 6 by 6 board.")
    print("Pick a spot by typing its row and column, like: 2 3")
    print("A number tells you how many mines are touching that spot.")
    print("# means a spot you haven't opened yet.")
    print("Open every safe spot to win. Hit a mine and you lose!")
    print("Happy Mining!")
    print()

    game_over = False
    while not game_over:
        show_board(board)
        r, c = get_move()

        if board[r][c]["open"]:
            print("That spot is already open. Pick another one.")
        elif board[r][c]["mine"]:
            show_mines(board)
            show_board(board)
            print("BOOM! You hit a mine. You lose.")
            game_over = True
        else:
            open_spot(board, r, c)
            if check_win(board):
                show_mines(board)
                show_board(board)
                print("You opened every safe spot. You win!")
                game_over = True


play_game()
