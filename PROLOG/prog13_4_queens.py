def is_safe(board, row, col, n):
    for i in range(row):
        if board[i] == col or abs(board[i] - col) == abs(i - row):
            return False
    return True

def solve_n_queens(n, row=0, board=None, solutions=None):
    if board is None:
        board = [-1] * n
    if solutions is None:
        solutions = []
    if row == n:
        solutions.append(board[:])
        return solutions
    for col in range(n):
        if is_safe(board, row, col, n):
            board[row] = col
            solve_n_queens(n, row + 1, board, solutions)
            board[row] = -1
    return solutions

solutions = solve_n_queens(4)
print(f"Total solutions for 4-Queens: {len(solutions)}")
for idx, sol in enumerate(solutions, 1):
    print(f"\nSolution {idx}:")
    for col in sol:
        row_str = ["Q" if c == col else "." for c in range(4)]
        print(" ".join(row_str))
