def dfs_limited(jug1, jug2, target, state, depth, visited):

    a, b = state

    if depth < 0:
        return False

    print(a, b)

    if a == target or b == target:
        print("Target reached!")
        return True

    visited.add(state)

    states = [
        (jug1, b),      # Fill jug1
        (a, jug2),      # Fill jug2
        (0, b),         # Empty jug1
        (a, 0),         # Empty jug2
        (a - min(a, jug2 - b), b + min(a, jug2 - b)),  # Pour jug1 -> jug2
        (a + min(b, jug1 - a), b - min(b, jug1 - a))   # Pour jug2 -> jug1
    ]

    for s in states:
        if s not in visited:
            if dfs_limited(jug1, jug2, target, s, depth - 1, visited):
                return True

    return False


def iterative_deepening_search(jug1, jug2, target):

    depth = 0

    while True:
        print("\nDepth Limit:", depth)
        visited = set()

        if dfs_limited(jug1, jug2, target, (0, 0), depth, visited):
            break

        depth += 1


iterative_deepening_search(4, 3, 2)