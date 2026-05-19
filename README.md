# Sudoku Solver

A Python implementation of a Sudoku puzzle solver using the **Backtracking Algorithm**.

## Features

- Solves any valid standard 9x9 Sudoku puzzle
- Clean grid display in the terminal
- Validates row, column, and 3x3 box constraints
- Optimised recursive backtracking with early exit

## Tech Stack

- **Language:** Python 3
- **Algorithm:** Backtracking (Recursive)

## How to Run

1. Make sure Python 3 is installed on your machine.
2. Clone this repository or download `sudoku_solver.py`.
3. Run the script:

```bash
python sudoku_solver.py
```

## How It Works

1. The algorithm scans the board for an empty cell (represented by `0`).
2. It tries placing numbers 1–9 in the empty cell.
3. If a number is valid (no conflict in row, column, or 3x3 box), it moves forward.
4. If no valid number exists, it **backtracks** to the previous cell and tries the next number.
5. This continues until the puzzle is fully solved or no solution is found.

## Sample Output

```
Unsolved Puzzle:
5 3 . | . 7 . | . . .
6 . . | 1 9 5 | . . .
. 9 8 | . . . | . 6 .
- - - - - - - - - - -
8 . . | . 6 . | . . 3
4 . . | 8 . 3 | . . 1
7 . . | . 2 . | . . 6
- - - - - - - - - - -
. 6 . | . . . | 2 8 .
. . . | 4 1 9 | . . 5
. . . | . 8 . | . 7 9

Solved Puzzle:
5 3 4 | 6 7 8 | 9 1 2
6 7 2 | 1 9 5 | 3 4 8
1 9 8 | 3 4 2 | 5 6 7
- - - - - - - - - - -
8 5 9 | 7 6 1 | 4 2 3
4 2 6 | 8 5 3 | 7 9 1
7 1 3 | 9 2 4 | 8 5 6
- - - - - - - - - - -
9 6 1 | 5 3 7 | 2 8 4
2 8 7 | 4 1 9 | 6 3 5
3 4 5 | 2 8 6 | 1 7 9
```

## Author

**Shahzadi Laiba** — Final-Year Software Engineering Student  
Wah Engineering College, University of Wah
