LANDMARKS = "roygbv"

with open("day2.txt") as f:
    waypoints = f.readline().strip()

#waypoints = "vbgyor"
print(waypoints)

def travel(current: str, target: str):
    pos = LANDMARKS.index(current)
    print(f"Robot currently at {pos}")
    dest = LANDMARKS.index(target)
    print(f"Robot going to {dest}")
    # We know pos in [0, 6) and dest is in [0, 6) so this trick is safe.
    if dest <= pos: dest += len(LANDMARKS)
    return dest - pos

current = "r"
distance = 0
for waypoint in waypoints:
    distance += travel(current, waypoint)
    current = waypoint
    print(f"Distance traveled: {distance}")


