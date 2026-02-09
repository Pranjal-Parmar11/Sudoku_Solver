def isSafe(board, row, col, n):
    for i in range(9):
        if board[i][col] == n:
            return False
        if board[row][i] == n:
            return False

    srow = (row // 3) * 3
    scol = (col // 3) * 3

    for i in range(srow, srow + 3):
        for j in range(scol, scol + 3):
            if board[i][j] == n:
                return False

    return True


def sudoku(board, row, col):
    if row == 9:
        return True

    nxtrow = row
    nxtcol = col + 1

    if nxtcol == 9:
        nxtrow = row + 1
        nxtcol = 0

    if board[row][col] != '.':
        return sudoku(board, nxtrow, nxtcol)

    for i in range(1, 10):
        ch = str(i)
        if isSafe(board, row, col, ch):
            board[row][col] = ch
            if sudoku(board, nxtrow, nxtcol):
                return True
            board[row][col] = '.'

    return False

board = []

print("Enter the Sudoku (use '.' for empty cells):")
for _ in range(9):
    row = list(input().strip())
    board.append(row)

if sudoku(board, 0, 0):
    print("Solved Sudoku:")
    for row in board:
        print(" ".join(row))
else:
    print("No solution exists")


