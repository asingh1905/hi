board = [' '] * 9

def show():
    print(board[0], '|', board[1], '|', board[2])
    print('--+---+--')
    print(board[3], '|', board[4], '|', board[5])
    print('--+---+--')
    print(board[6], '|', board[7], '|', board[8])
    print()

def check_winner():
    for a, b, c in [(0, 1, 2), (3, 4, 5), (6, 7, 8),
                    (0, 3, 6), (1, 4, 7), (2, 5, 8),
                    (0, 4, 8), (2, 4, 6)]:
        if board[a] == board[b] == board[c] != ' ':
            return board[a]
    return None

moves = [0, 4, 1, 3, 2]
for turn, pos in enumerate(moves):
    p = 'X' if turn % 2 == 0 else 'O'
    board[pos] = p
    print(f"Player {p} plays at position {pos + 1}:")
    show()
    winner = check_winner()
    if winner:
        print(winner, "wins!")
        break
else:
    print("Draw!")
