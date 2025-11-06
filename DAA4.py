def solve_n_queens_with_first(n, first_row, first_col):
    if not (0 <= first_row < n and 0 <= first_col < n):
        raise ValueError("first_row and first_col must be within [0, n-1]")

    # board_by_row[r] = c means queen at row r is placed in column c; -1 if not placed yet
    board_by_row = [-1] * n
    board_by_row[first_row] = first_col

    # sets for fast conflict checks
    cols = {first_col}
    diag1 = {first_row + first_col}   # r + c
    diag2 = {first_row - first_col}   # r - c

    def backtrack(row):
        # proceed row by row
        if row == n:
            return True  # all rows handled

        # if the row already has the pre-placed queen, skip to next row
        if board_by_row[row] != -1:
            return backtrack(row + 1)

        for c in range(n):
            if (c in cols) or ((row + c) in diag1) or ((row - c) in diag2):
                continue

            # place queen
            board_by_row[row] = c
            cols.add(c)
            diag1.add(row + c)
            diag2.add(row - c)

            if backtrack(row + 1):
                return True  # solution found

            # undo placement (backtrack)
            board_by_row[row] = -1
            cols.remove(c)
            diag1.remove(row + c)
            diag2.remove(row - c)

        # no column worked for this row
        return False

    # start from row 0
    solved = backtrack(0)
    if not solved:
        return None

    # build printable board
    board = []
    for r in range(n):
        row_list = ['.'] * n
        c = board_by_row[r]
        if c != -1:
            row_list[c] = 'Q'
        board.append(''.join(row_list))
    return board



if __name__ == "__main__":
    # Example 1: classic 8-queens with first queen at row 0, col 0
    n = 8
    first_r, first_c = 0, 0
    solution = solve_n_queens_with_first(n, first_r, first_c)
    if solution:
        print(f"Solution for n={n} with first queen at ({first_r},{first_c}):")
        for row in solution:
            print(row)
    else:
        print(f"No solution for n={n} with first queen at ({first_r},{first_c})")

    print("\n" + "-"*40 + "\n")

    # Example 2: 8-queens with first queen at row 0, col 3
    first_r, first_c = 0, 3
    solution = solve_n_queens_with_first(n, first_r, first_c)
    if solution:
        print(f"Solution for n={n} with first queen at ({first_r},{first_c}):")
        for row in solution:
            print(row)
    else:
        print(f"No solution for n={n} with first queen at ({first_r},{first_c})")
