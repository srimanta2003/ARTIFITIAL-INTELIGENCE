def minimax(node, maximizing, values, children):
    if node not in children:
        return values[node]
    if maximizing:
        best = float('-inf')
        for child in children[node]:
            best = max(best, minimax(child, False, values, children))
        return best
    else:
        best = float('inf')
        for child in children[node]:
            best = min(best, minimax(child, True, values, children))
        return best


def main():
    values = {'a': 3, 'b': 5, 'c': 2, 'd': 9, 'e': 12, 'f': 5, 'g': 23, 'h': 23}
    children = {
        'root': ['x', 'y'],
        'x': ['a', 'b', 'c'],
        'y': ['d', 'e', 'f'],
    }
    score = minimax('root', True, values, children)
    print('Minimax result:', score)


if __name__ == '__main__':
    main()
