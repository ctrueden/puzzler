# Identify the three most common IDs in the list.

# -- fast/one-pass ugly way --

# TODO: Eric tell us why you hate us for this. :-)

from collections import defaultdict
from sys import exit

counts: dict[int, int] = defaultdict(int)
max0: tuple[int, int] = (0, 0)
max1: tuple[int, int] = (0, 0)
max2: tuple[int, int] = (0, 0)
with open("day1.txt") as f:
    while True:
        line = f.readline()
        if not line: break
        num = int(line)
        counts[num] += 1
        if counts[num] > max0[1]: max0 = (num, counts[num])
        elif counts[num] > max1[1]: max1 = (num, counts[num])
        elif counts[num] > max2[1]: max2 = (num, counts[num])

print(max0)
print(max1)
print(max2)
print(max0[0] * max1[0] * max2[0])
exit(0)

# -- slow/three-pass way --

from math import prod
from collections import Counter

with open("day1.txt") as f:
    lines = f.readlines()

c = Counter(lines)

#print(c)
common = c.most_common()
print(common[:3])

result = prod(int(c[0]) for c in common[:3])
print(result)

