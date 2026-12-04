# Chris:
# - Collect available instructions into a Counter
# - Run through the start position character repeatedly until exhausted.
# - Then check the next best one -- iterate through all those (if zero, it's zero iterations, so this is fine)
# - Repeat until all waypoint types are checked.

# rrrrrrr....
# vvvvvvvvv...
# bbbbbb....
#
# - Observation: instead of looping and count -= 1 every time, just increment by distance*count per type

from collections import Counter
LANDMARKS = "roygbv"

with open("day2.txt") as f:
    waypoints = f.readline().strip()

"""
The program vrvbvg could be rearranged into rvvvbg, a total distance of 33.
The program groovyyoyo could be rearranged for a total distance of 55.
The program roygbvroygbvroygbv could be rearranged for a total distance of 103.
"""
#waypoints = "vrvbvg"
#waypoints = "groovyyoyo"
#waypoints = "roygbvroygbvroygbv"

counts: dict[str, int] = Counter(waypoints)
distance = 1
for index in range(0, len(LANDMARKS)):
    distance -= 1
    landmark = LANDMARKS[-index]
    count = counts[landmark]
    distance += count * 6
    print(f"Landmark {landmark} appears {count} times; distance -> {distance}.")
    counts[landmark] = 0
    if max(counts.values()) == 0: break  # Stop stepping backwards if there's nothing left.

