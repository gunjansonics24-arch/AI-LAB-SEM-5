board = [" "] * 9

def display():
    for i in range(0, 9, 3):
        print(" | ".join(board[i:i+3]))
        if i < 6:
            print("---------")

def winner(player):
    combinations = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    return any(
        all(board[i] == player for i in line)
        for line in combinations
    )

def minimax(maximizing):
    if winner("O"):
        return 1
    if winner("X"):
        return -1
    if " " not in board:
        return 0

    scores = []

    for i in range(9):
        if board[i] == " ":
            board[i] = "O" if maximizing else "X"
            scores.append(minimax(not maximizing))
            board[i] = " "

    return max(scores) if maximizing else min(scores)

def computer_move():
    best_score = -float("inf")
    position = -1

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(False)
            board[i] = " "

            if score > best_score:
                best_score = score
                position = i

    board[position] = "O"

print("TIC TAC TOE")
print("Human: X | Computer: O")
print("Enter positions from 1 to 9")

while True:
    display()

    try:
        move = int(input("Enter your move: ")) - 1
    except ValueError:
        print("Enter a valid number")
        continue

    if move not in range(9) or board[move] != " ":
        print("Invalid move")
        continue

    board[move] = "X"

    if winner("X"):
        display()
        print("Human wins!")
        break

    if " " not in board:
        display()
        print("Game Draw!")
        break

    computer_move()

    if winner("O"):
        display()
        print("Computer wins!")
        break

    if " " not in board:
        display()
        print("Game Draw!")
        break
