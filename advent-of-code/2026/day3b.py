with open("day3.txt") as f:
    grid = [line.strip() for line in f.readlines()]


def is_square(grid, x, y, size, rotation=0, tree="#"):
    xx = x + size
    yy = y + size
    #if xx >= len(grid) or yy >= len(grid): return False
    return (
        grid[x + rotation][y] == tree and
        grid[xx][y + rotation] == tree and
        grid[x][yy - rotation] == tree and
        grid[xx - rotation][yy] == tree
    )


"""
SIZE 4:
#...#
.....
.....
.....
#...#

ROTATION 1:
  .#...
  ....#xz
  .....
zx#....
  ...#.
     x
     z

ROTATION 3:
...#.
#....
.....
....#
.#...
"""

def count_squares(grid, tree="#"):
    h = len(grid)
    w = len(grid[0])
    count = 0
    for y in range(h):
        print(f"{y}", flush=True)
        for x in range(w):
            for size in range(1, min(w, h)):
                if x + size >= w or y + size >= h: break
                for rotation in range(size):
                    count += 1 if is_square(grid, x, y, size=size, rotation=rotation) else 0
    return count


one_nine_six_grid = [
    "#######",
    "#######",
    "#######",
    "#######",
    "#######",
    "#######",
    "#######"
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
print(count_squares(one_nine_six_grid))  # 30

print(count_squares(grid))  # 1219

