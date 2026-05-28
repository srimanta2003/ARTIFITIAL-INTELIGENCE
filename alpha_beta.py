def minimax(node, depth, alpha, beta, maximizing_player, values, children):
    if depth == 0 or node not in children:
        return values[node]
    if maximizing_player:
        value = float('-inf')
        for child in children[node]:
            value = max(value, minimax(child, depth-1, alpha, beta, False, values, children))
            alpha = max(alpha, value)
            if alpha >= beta:
                break
        return value
    else:
        value = float('inf')
        for child in children[node]:
            value = min(value, minimax(child, depth-1, alpha, beta, True, values, children))
            beta = min(beta, value)
            if alpha >= beta:
                break
        return value


def main():
    values = {
        'a': 3, 'b': 5, 'c': 6, 'd': 9,
        'e': 1, 'f': 2, 'g': 0, 'h': -1,
    }
    children = {
        'root': ['p', 'q'],
        'p': ['a', 'b', 'c'],
        'q': ['d', 'e', 'f'],
    }
    result = minimax('root', 2, float('-inf'), float('inf'), True, values, children)
    print('Alpha-Beta Pruning result:', result)


if __name__ == '__main__':
    main()
