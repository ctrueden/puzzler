# Identify the three most common IDs in the list.

# -- fast/one-pass ugly way --

# TODO: Eric tell us how to do this in a single pass :-0
# THE BELOW FAST/UGLY CODE DOES NOT WORK, OF COURSE.

from collections import defaultdict
from sys import exit

counts: dict[int, int] = defaultdict(int)
min0: tuple[int, int] = (0, 99999999999999999999)
min1: tuple[int, int] = (0, 99999999999999999999)
min2: tuple[int, int] = (0, 99999999999999999999)
with open("day1.txt") as f:
    while True:
        line = f.readline()
        if not line: break
        num = int(line)
        counts[num] += 1
        if counts[num] < min0[1]: min0 = (num, counts[num])
        elif counts[num] < min1[1]: min1 = (num, counts[num])
        elif counts[num] < min2[1]: min2 = (num, counts[num])

print(min0)
print(min1)
print(min2)
print(min0[0] * min1[0] * min2[0])
exit(0)

# -- slow/three-pass way --

from math import prod
from collections import Counter

with open("day1.txt") as f:
    lines = f.readlines()

c = Counter(lines)

#print(c)
common = c.most_common()
print(common[-3:])

result = prod(int(c[0]) for c in common[-3:])
print(result)

