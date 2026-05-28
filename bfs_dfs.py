from collections import deque

GRAPH = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}


def bfs(start):
    visited = []
    queue = deque([start])
    while queue:
        node = queue.popleft()
        if node not in visited:
            visited.append(node)
            queue.extend(GRAPH.get(node, []))
    return visited


def dfs(start, visited=None):
    if visited is None:
        visited = []
    visited.append(start)
    for neighbor in GRAPH.get(start, []):
        if neighbor not in visited:
            dfs(neighbor, visited)
    return visited


def main():
    print("BFS traversal:", bfs('A'))
    print("DFS traversal:", dfs('A'))


if __name__ == '__main__':
    main()
