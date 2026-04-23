
board = [" " for _ in range(9)]

def print_board():
    print()
    for i in range(0, 9, 3):
        print(board[i] + " | " + board[i+1] + " | " + board[i+2])
        if i < 6:
            print("--+---+--")
    print() 

def check_winner(b, player):
    win_conditions = [
        [0,1,2],[3,4,5],[6,7,8],  # rows
        [0,3,6],[1,4,7],[2,5,8],  # cols
        [0,4,8],[2,4,6]           # diagonals
    ]
    for condition in win_conditions:
        if all(b[i] == player for i in condition):
            return True
    return False

def is_full(b):
    return " " not in b

def minimax(b, is_maximizing):
    if check_winner(b, "O"):
        return 1
    if check_winner(b, "X"):
        return -1
    if is_full(b):
        return 0

    if is_maximizing:
        best_score = -float("inf")
        for i in range(9):
            if b[i] == " ":
                b[i] = "O"
                score = minimax(b, False)
                b[i] = " "
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = float("inf")
        for i in range(9):
            if b[i] == " ":
                b[i] = "X"
                score = minimax(b, True)
                b[i] = " "
                best_score = min(score, best_score)
        return best_score

def ai_move():
    best_score = -float("inf")
    move = 0
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(board, False)
            board[i] = " "
            if score > best_score:
                best_score = score
                move = i
    board[move] = "O"

def player_move():
    while True:
        try:
            pos = int(input("Enter position (1-9): ")) - 1
            if board[pos] == " ":
                board[pos] = "X"
                break
            else:
                print("place full")
        except:
            print("Enter an error")

def play():
    print("Welcome to Tic Tac Toe!")
    print("You = X | AI = O")

    while True:
        print_board()
        player_move()

        if check_winner(board, "X"):
            print_board()
            print("You win 🎉")
            break

        if is_full(board):
            print_board()
            print("Draw 😐")
            break

        ai_move()

        if check_winner(board, "O"):
            print_board()
            print("AI wins 🤖")
            break

        if is_full(board):
            print_board()
            print("Draw 😐")
            break

play()




