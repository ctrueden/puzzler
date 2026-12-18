# six colors: red (r), orange (o), yellow (y), green (g), blue (b), and violet (v).

from types import GeneratorType
from itertools import product


with open("day4.txt") as f:
    lines = [line.strip() for line in f.readlines()]


barcode = "".join(lines)
print(barcode[:20])
# ??b???o??????v??b?r?
# 01010101010101010101
# 012012012012...


# WE WANT LESS STUPID!
# For a given length, we want (index % length) same color.
#                       AND   ((index + 1) % length) same color.
#                       AND... up to (index + length - 1).


for length in range(1, len(barcode) + 1):
    stuff = [None] * length
    for i, color in enumerate(barcode):
        if color == "?":
            # There is no fixed color here; we can just keep going.
            continue
        position = i % length
        if stuff[position] is None:
            # Fill in the fixed color we found.
            stuff[position] = color
        elif stuff[position] != color:
            # There is already a fixed color here, and it is NON-MATCHING.
            break
    else:
        print(stuff)
        print(length)
        import sys; sys.exit(0)


print("YOU HAVE FAILED ME FOR THE LAST TIME")
