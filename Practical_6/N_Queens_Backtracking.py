def is_safe(board, row, col, n):

    # Check column
    for i in range(row):
        if board[i] == col:
            return False

    # Check diagonal
    for i in range(row):
        if abs(board[i] - col) == abs(i - row):
            return False

    return True


def solve_n_queens(board, row, n):

    # All queens are placed
    if row == n:
        return True

    # Try placing queen in each column
    for col in range(n):

        if is_safe(board, row, col, n):

            board[row] = col

            if solve_n_queens(board, row + 1, n):
                return True

            # Backtrack
            board[row] = -1

    return False


# Main program
n = 4
board = [-1] * n

if solve_n_queens(board, 0, n):

    print("Solution for N-Queens:")

    for i in range(n):
        for j in range(n):

            if board[i] == j:
                print("Q", end=" ")
            else:
                print(".", end=" ")

        print()

else:
    print("No solution exists")
