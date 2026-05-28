from collections import deque

CAPACITY = (8, 5)
TARGET = 4

ACTIONS = [
    "fill(0)",
    "fill(1)",
    "empty(0)",
    "empty(1)",
    "pour(0,1)",
    "pour(1,0)",
]


def neighbors(state):
    a, b = state
    yield (CAPACITY[0], b), "fill(0)"
    yield (a, CAPACITY[1]), "fill(1)"
    yield (0, b), "empty(0)"
    yield (a, 0), "empty(1)"

    amount = min(a, CAPACITY[1] - b)
    yield (a - amount, b + amount), "pour(0,1)"

    amount = min(b, CAPACITY[0] - a)
    yield (a + amount, b - amount), "pour(1,0)"


def solve():
    start = (0, 0)
    queue = deque([start])
    parent = {start: None}
    action = {start: None}

    while queue:
        state = queue.popleft()
        if TARGET in state:
            path = []
            while state is not None:
                path.append((state, action[state]))
                state = parent[state]
            path.reverse()
            return path

        for nxt, act in neighbors(state):
            if nxt not in parent:
                parent[nxt] = state
                action[nxt] = act
                queue.append(nxt)
    return None


def main():
    path = solve()
    print("Water Jug Problem (8,5) => 4 liters")
    if not path:
        print("No solution found")
        return
    for state, act in path:
        if act:
            print(f"{act} -> {state}")
        else:
            print(f"Start: {state}")


if __name__ == "__main__":
    main()
