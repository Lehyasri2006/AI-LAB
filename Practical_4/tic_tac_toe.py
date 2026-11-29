# Tic-Tac-Toe using Minimax and Alpha-Beta Pruning

import math

# Initialize the board
board = [' ' for _ in range(9)]

# Display the board
def display_board():
    print()
    for i in range(0, 9, 3):
        print('|'.join(board[i:i+3]))
        if i < 6:
            print("-----")
    print()


# Check winner
def check_winner(player):
    win_positions = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b, c in win_positions:
        if board[a] == board[b] == board[c] == player:
            return True
    return False


# Check if board is full
def is_full():
    return ' ' not in board


# Minimax with Alpha-Beta Pruning
def minimax(is_maximizing, alpha, beta):

    if check_winner('O'):
        return 1

    if check_winner('X'):
        return -1

    if is_full():
        return 0

    if is_maximizing:
        best_score = -math.inf

        for i in range(9):
            if board[i] == ' ':
                board[i] = 'O'
                score = minimax(False, alpha, beta)
                board[i] = ' '

                best_score = max(best_score, score)
                alpha = max(alpha, best_score)

                if beta <= alpha:
                    break

        return best_score

    else:
        best_score = math.inf

        for i in range(9):
            if board[i] == ' ':
                board[i] = 'X'
                score = minimax(True, alpha, beta)
                board[i] = ' '

                best_score = min(best_score, score)
                beta = min(beta, best_score)

                if beta <= alpha:
                    break

        return best_score


# Find best move for AI
def best_move():
    best_score = -math.inf
    move = None

    for i in range(9):
        if board[i] == ' ':
            board[i] = 'O'
            score = minimax(False, -math.inf, math.inf)
            board[i] = ' '

            if score > best_score:
                best_score = score
                move = i

    return move


# Main game
print("Tic-Tac-Toe Game")
print("You are X, AI is O")
print("Enter positions from 1 to 9")

display_board()

while True:

    # Human turn
    try:
        pos = int(input("Enter your position (1-9): ")) - 1
    except ValueError:
        print("Enter a valid number.")
        continue

    if pos < 0 or pos > 8 or board[pos] != ' ':
        print("Invalid position! Try again.")
        continue

    board[pos] = 'X'
    display_board()

    if check_winner('X'):
        print("You Win!")
        break

    if is_full():
        print("Match Draw!")
        break

    # AI turn
    print("AI is thinking...")
    move = best_move()
    board[move] = 'O'

    display_board()

    if check_winner('O'):
        print("AI Wins!")
        break

    if is_full():
        print("Match Draw!")
        break
