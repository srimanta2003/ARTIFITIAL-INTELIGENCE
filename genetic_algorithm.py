import random

TARGET = 'HELLO'
POPULATION_SIZE = 20
MUTATION_RATE = 0.2
CHARS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ '


def fitness(candidate):
    return sum(1 for a, b in zip(candidate, TARGET) if a == b)


def random_gene():
    return random.choice(CHARS)


def random_individual():
    return ''.join(random_gene() for _ in TARGET)


def crossover(a, b):
    pivot = random.randint(1, len(a)-1)
    return a[:pivot] + b[pivot:]


def mutate(individual):
    return ''.join(
        random_gene() if random.random() < MUTATION_RATE else ch
        for ch in individual
    )


def evolve():
    population = [random_individual() for _ in range(POPULATION_SIZE)]
    for generation in range(1000):
        population.sort(key=fitness, reverse=True)
        if population[0] == TARGET:
            return generation, population[0]
        next_gen = population[:5]
        while len(next_gen) < POPULATION_SIZE:
            parents = random.sample(population[:10], 2)
            child = mutate(crossover(parents[0], parents[1]))
            next_gen.append(child)
        population = next_gen
    return None, population[0]


def main():
    print('Genetic Algorithm Example')
    generation, best = evolve()
    print('Best:', best)
    print('Generation:', generation)


if __name__ == '__main__':
    main()
