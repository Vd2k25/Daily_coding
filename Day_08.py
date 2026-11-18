from collections import deque

# State: (Missionaries, Cannibals, Boat)
# Boat: 0 = Left, 1 = Right

start = (3, 3, 0)
goal = (0, 0, 1)
queue = deque([(start, [start])])
visited = {start}
moves = [(1, 0), (2, 0), (0, 1),
         (0, 2), (1, 1)]

while queue:
    state, path = queue.popleft()
    m, c, boat = state
    if state == goal:
        print("Solution:")
        for s in path:
            print(s)
        break

    for x, y in moves:
        if boat == 0:
            new_m = m - x
            new_c = c - y
            new_boat = 1
        else:
            new_m = m + x
            new_c = c + y
            new_boat = 0

        rm = 3 - new_m
        rc = 3 - new_c

        if (0 <= new_m <= 3 and 0 <= new_c <= 3
            and (new_m == 0 or new_m >= new_c)
            and (rm == 0 or rm >= rc)):

            new_state = (new_m, new_c, new_boat)

            if new_state not in visited:
                visited.add(new_state)
                queue.append((new_state, path + [new_state]))
else:
    print("No solution")
