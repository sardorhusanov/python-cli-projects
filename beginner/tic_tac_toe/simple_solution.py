def print_board(board):
    sep = "---+---+---"
    print(sep)
    for row in board:
        print(f" {row[0]} | {row[1]} | {row[2]} ")
        print(sep)

def check_winner(board, player):
    win_conditions = [
        [(0,0), (0,1), (0,2)], [(1,0), (1,1), (1,2)], [(2,0), (2,1), (2,2)],
        [(0,0), (1,0), (2,0)], [(0,1), (1,1), (2,1)], [(0,2), (1,2), (2,2)],
        [(0,0), (1,1), (2,2)], [(0,2), (1,1), (2,0)]
    ]
    for condition in win_conditions:
        if all(board[r][c] == player for r, c in condition):
            return True
    return False

board = [[" " for _ in range(3)] for _ in range(3)]
moves_left = 9
current_player = "X"

while moves_left > 0:
    print_board(board)
    print(f"Player {current_player}'s turn")
    
    try:
        row = int(input("Enter row (0-2): "))
        col = int(input("Enter col (0-2): "))
        
        if not (0 <= row <= 2 and 0 <= col <= 2):
            print("Out of bounds!")
            continue
            
        if board[row][col] != " ":
            print("Cell occupied!")
            continue
            
        board[row][col] = current_player
        moves_left -= 1
        
        if check_winner(board, current_player):
            print_board(board)
            print(f"Player {current_player} wins on the final move!")
            break
        elif moves_left == 0:
            print_board(board)
            print("It's a draw!")
            break
            
        current_player = "O" if current_player == "X" else "X"
        
    except ValueError:
        print("Invalid input! Numbers only.")