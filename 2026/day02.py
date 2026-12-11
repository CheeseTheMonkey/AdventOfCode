from collections import Counter
from common import read_input
from itertools import cycle


waypoints = cycle("roygbv")
next(waypoints)

path = read_input(2)[0]

count = 0

for point in path:
    for waypoint in waypoints:
        count += 1
        if point == waypoint:
            break

print(count)


path_count = Counter("rybryb")
path_count = Counter(path)
new_count = 0
step = 5
for l in "rvbgyo":
    if path_count[l]:
        print(l, step)
        new_count += step
        step = 5 # wierdness here, assuming there's an "r" in the input, this makes the final print 1 less than the answer
        new_count += 6*(path_count[l]-1)
    else:
        step -= 1

print(new_count)
