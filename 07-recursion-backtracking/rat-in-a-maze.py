
def solve_maze(maze, n):
    solution = [[0] * n for _ in range(n)]

    def is_safe(row, col):
        return (
            row >= 0 and row < n and
            col >= 0 and col < n and
            maze[row][col] == 1 and
            solution[row][col] == 0
        )

    def solve(row, col):
        if row == n - 1 and col == n - 1:
            solution[row][col] = 1
            return True

        if is_safe(row, col):
            solution[row][col] = 1

            if solve(row + 1, col):
                return True


            if solve(row, col + 1):
                return True

 
            solution[row][col] = 0

        return False

    if solve(0, 0):
        for row in solution:
            print(*row)
    else:
        print("No Path Found")


n = int(input())

maze = []
for i in range(n):
    maze.append(list(map(int, input().split())))

solve_maze(maze, n)
