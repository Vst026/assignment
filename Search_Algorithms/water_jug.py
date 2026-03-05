def water_jug_dls(jug1, jug2, target, state, depth, visited):

    a, b = state

    if depth < 0:
        return False

    print(a, b)

    if a == target or b == target:
        print("Target reached!")
        return True

    visited.add(state)

    states = [

        (jug1, b),      # fill jug1
        (a, jug2),      # fill jug2
        (0, b),         # empty jug1
        (a, 0),         # empty jug2

        (a - min(a, jug2 - b), b + min(a, jug2 - b)),  # pour jug1 → jug2
        (a + min(b, jug1 - a), b - min(b, jug1 - a))   # pour jug2 → jug1
    ]

    for s in states:
        if s not in visited:
            if water_jug_dls(jug1, jug2, target, s, depth - 1, visited):
                return True

    return False


# depth limit
depth_limit = 5
visited = set()

water_jug_dls(4, 3, 2, (0,0), depth_limit, visited)