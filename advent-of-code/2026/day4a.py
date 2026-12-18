# six colors: red (r), orange (o), yellow (y), green (g), blue (b), and violet (v).

from types import GeneratorType
from itertools import product
ex = [
["rgbrgbrgbr"],  # 3
["?rv"],         # 2
["o??v???y"],    # 5
["??bg?v??"],    # 4
["??b?????"],    # 1
["???"]          # 1
]
# expected: 16 (3 + 2 + 5 + 4 + 1 + 1)


def can_produce(sequence: str, desired: str) -> bool:
    repeats: int = int(len(desired) / len(sequence))
    result = sequence * (repeats + 1)
    for (r, d) in zip(result, desired):
        if d != "?" and r != d: return False
    return True


with open("day4.txt") as f:
    lines = [line.strip() for line in f.readlines()]


# WE WANT STUPID!
# Create a function that determines whether or not a code can generate the given barcode.
# Using itertools, generate every possible instruction set, till we find one that works, shortest to longest.

def dumb_sequences(length: int) -> GeneratorType[str]:
    for n in range(1, length + 1):
        for sequence in product("roygbv", repeat=n):
            yield "".join(sequence)


count = 0
for line in lines:
    print
    print(f"[{line}]")
    for sequence in dumb_sequences(len(line)):
        if can_produce(sequence, line):
            print(sequence)
            count += len(sequence)
            break
print(count)
