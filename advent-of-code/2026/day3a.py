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


def count_squares(grid, tree="#"):
    h = len(grid)
    w = len(grid[0])
    count = 0
    for y in range(h):
        for x in range(w):
            for size in range(1, min(w, h)):
                count += 1 if is_square(grid, x, y, size) else 0
    return count


thirty_grid = [
    "#####",
    "#####",
    "#####",
    "#####",
    "#####"
]


fun_grid = [
    "#.#.#",
    ".....",
    "#.#.#",
    ".....",
    "#.#.#",
]

print(is_square(fun_grid, 0, 0, 2))  # Yep
print(is_square(fun_grid, 2, 1, 2))  # Nope

print(count_squares(fun_grid))  # 5
print(count_squares(thirty_grid))  # 30

print(count_squares(grid))  # 300?
