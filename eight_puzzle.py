import heapq

START = (1, 2, 3,
         4, 0, 6,
         7, 5, 8)
GOAL = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)

MOVES = {
    0: [1, 3],
    1: [0, 2, 4],
    2: [1, 5],
    3: [0, 4, 6],
    4: [1, 3, 5, 7],
    5: [2, 4, 8],
    6: [3, 7],
    7: [4, 6, 8],
    8: [5, 7],
}


def manhattan(state):
    distance = 0
    for index, value in enumerate(state):
        if value == 0:
            continue
        target_index = value - 1
        distance += abs(index // 3 - target_index // 3) + abs(index % 3 - target_index % 3)
    return distance


def neighbors(state):
    zero = state.index(0)
    for move in MOVES[zero]:
        new_state = list(state)
        new_state[zero], new_state[move] = new_state[move], new_state[zero]
        yield tuple(new_state), f"swap {zero} {move}"


def solve(start):
    queue = []
    heapq.heappush(queue, (manhattan(start), 0, start, None, None))
    visited = {start: (0, None, None)}

    while queue:
        _, cost, state, parent, action = heapq.heappop(queue)
        if state == GOAL:
            path = []
            while state is not None:
                prev = visited[state]
                path.append((state, prev[2]))
                state = prev[1]
            return list(reversed(path))

        for nxt, act in neighbors(state):
            new_cost = cost + 1
            if nxt not in visited or new_cost < visited[nxt][0]:
                visited[nxt] = (new_cost, state, act)
                priority = new_cost + manhattan(nxt)
                heapq.heappush(queue, (priority, new_cost, nxt, state, act))
    return None


def pretty_print(state):
    for i in range(0, 9, 3):
        print(state[i:i+3])


def main():
    print("8-Puzzle Problem using A*")
    path = solve(START)
    if not path:
        print("No solution found")
        return
    for state, action in path:
        if action:
            print(action)
        pretty_print(state)
        print()


if __name__ == "__main__":
    main()
