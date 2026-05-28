import random


def objective(x):
    return -(x - 3) ** 2 + 10


def hill_climb(start, step=0.5, max_iter=50):
    current = start
    current_score = objective(current)
    for i in range(max_iter):
        neighbors = [current + step, current - step]
        next_state = current
        next_score = current_score
        for candidate in neighbors:
            score = objective(candidate)
            if score > next_score:
                next_state, next_score = candidate, score
        if next_score <= current_score:
            break
        current, current_score = next_state, next_score
    return current, current_score


def main():
    print("Hill Climbing Optimization")
    starts = [-10, -5, 0, 5, 10]
    for start in starts:
        optimum, score = hill_climb(start)
        print(f"start={start}, optimum={optimum}, score={score}")


if __name__ == "__main__":
    main()
