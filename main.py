board = [ " " for _ in range(9) ]

def show_board(board):
    print()
    print(f"{board[0]} | {board[1]} | {board[2]}")
    print(f"{board[3]} | {board[4]} | {board[5]}")
    print(f"{board[6]} | {board[7]} | {board[8]}")
    print()


def check_win(player):
    win_comb = [
        (0, 1, 2) , (3,4,5) , (6,7,8),
        (0 , 3 , 6) , (1, 4, 7), (2, 5, 8),
        (0 , 4, 8) , (2, 4, 6)
    ]
    for a,b,c in win_comb:
        if board[a] == board[b] == board[c] == player:
            return True
    return False

def check_draw():
    return " " not in board

def move_is_possible(index, board):
    is_valid = True
    # valid range
    if index > 8 or index < 0:
        is_valid = False
    # not taken
    if board[index] != " ":
        is_valid = False
    return is_valid
    

def play():
    player = "X"
    while True:
        print(f"player {player}'s turn: (1-9)")
        move = int(input()) - 1
        
        if move_is_possible(move, board):
            board[move] = player
            show_board(board)
        else:
            print("Choose a valid number!")
            continue

        if check_win(player) == True:
            print(f"✅ Hooraa, {player} won the game!")
            break

        if check_draw() == True:
            print("😓 No winner!")
            break

        player = "O" if player == "X" else "X"

if __name__ == "__main__":
    play()