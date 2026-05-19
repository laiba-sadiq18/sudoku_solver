# ============================================================
#  Sudoku Solver — Backtracking Algorithm
#  Author : Shahzadi Laiba
#  Tech   : Python
# ============================================================

def print_board(board):
    """Display the Sudoku board in a readable grid format."""
    for i, row in enumerate(board):
        if i % 3 == 0 and i != 0:
            print("- - - - - - - - - - -")
        row_str = ""
        for j, num in enumerate(row):
            if j % 3 == 0 and j != 0:
                row_str += "| "
            row_str += (str(num) if num != 0 else ".") + " "
        print(row_str)


def find_empty(board):
    """Find the next empty cell (represented by 0)."""
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                return (i, j)
    return None


def is_valid(board, row, col, num):
    """Check if placing num at board[row][col] is valid."""
    # Check the row
    if num in board[row]:
        return False

    # Check the column
    if num in [board[i][col] for i in range(9)]:
        return False

    # Check the 3x3 box
    box_row = (row // 3) * 3
    box_col = (col // 3) * 3
    for i in range(box_row, box_row + 3):
        for j in range(box_col, box_col + 3):
            if board[i][j] == num:
                return False

    return True


def solve(board):
    """
    Solve the Sudoku puzzle using backtracking.
    Returns True if solved, False if no solution exists.
    """
    empty = find_empty(board)
    if not empty:
        return True  # No empty cells — puzzle is solved

    row, col = empty

    for num in range(1, 10):
        if is_valid(board, row, col, num):
            board[row][col] = num

            if solve(board):
                return True

            # Backtrack
            board[row][col] = 0

    return False


# ── Main ──────────────────────────────────────────────────

if __name__ == "__main__":
    # 0 represents an empty cell
    puzzle = [
        [5, 3, 0, 0, 7, 0, 0, 0, 0],
        [6, 0, 0, 1, 9, 5, 0, 0, 0],
        [0, 9, 8, 0, 0, 0, 0, 6, 0],
        [8, 0, 0, 0, 6, 0, 0, 0, 3],
        [4, 0, 0, 8, 0, 3, 0, 0, 1],
        [7, 0, 0, 0, 2, 0, 0, 0, 6],
        [0, 6, 0, 0, 0, 0, 2, 8, 0],
        [0, 0, 0, 4, 1, 9, 0, 0, 5],
        [0, 0, 0, 0, 8, 0, 0, 7, 9],
    ]

    print("Unsolved Puzzle:")
    print_board(puzzle)
    print()

    if solve(puzzle):
        print("Solved Puzzle:")
        print_board(puzzle)
    else:
        print("No solution exists for this puzzle.")
