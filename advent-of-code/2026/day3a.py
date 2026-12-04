with open("day3.txt") as f:
    grid = [line.strip() for line in f.readlines()]


def is_square(grid, x, y, size, tree="#"):
    xx = x + size
    yy = y + size
    if xx >= len(grid) or yy >= len(grid): return False
    return (
        grid[x][y] == tree and
        grid[xx][y] == tree and
        grid[x][yy] == tree and
        grid[xx][yy] == tree
    )


grid = [
    "#.#.#",
    ".....",
    "#.#.#",
    ".....",
    "#.#.#",
]
print(is_square(grid, 0, 0, 2))  # Yep
print(is_square(grid, 2, 1, 2))  # Nope

# START HERE: Actually analyze the whole grid!
