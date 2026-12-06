
def solve_n_queens(n):
    board = [["."] * n for _ in range(n)]

    def is_safe(row, col):
        # Check the same column
        for i in range(row):
            if board[i][col] == "Q":
                return False

        # Check upper-left diagonal
        i = row - 1
        j = col - 1

        while i >= 0 and j >= 0:
            if board[i][j] == "Q":
                return False
            i -= 1
            j -= 1

        # Check upper-right diagonal
        i = row - 1
        j = col + 1

        while i >= 0 and j < n:
            if board[i][j] == "Q":
                return False
            i -= 1
            j += 1

        return True

    def backtrack(row):
        if row == n:
            for line in board:
                print("".join(line))
            print()
            return

        for col in range(n):
            if is_safe(row, col):
                board[row][col] = "Q"

                backtrack(row + 1)

                board[row][col] = "."

    backtrack(0)


n = int(input())

solve_n_queens(n)
