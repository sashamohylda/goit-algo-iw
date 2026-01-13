import random
import math

def sphere_function(x):
    return sum(xi ** 2 for xi in x)


def random_point(bounds):
    return [random.uniform(low, high) for low, high in bounds]


def clip(point, bounds):
    return [
        max(min(point[i], bounds[i][1]), bounds[i][0])
        for i in range(len(point))
    ]


# Hill Climbing
def hill_climbing(func, bounds, iterations=1000, epsilon=1e-6):
    current = random_point(bounds)
    current_value = func(current)

    step = 0.1

    for _ in range(iterations):
        neighbor = [
            current[i] + random.uniform(-step, step)
            for i in range(len(bounds))
        ]
        neighbor = clip(neighbor, bounds)
        neighbor_value = func(neighbor)

        if abs(current_value - neighbor_value) < epsilon:
            break

        if neighbor_value < current_value:
            current, current_value = neighbor, neighbor_value

    return current, current_value


def random_local_search(func, bounds, iterations=1000, epsilon=1e-6):
    best = random_point(bounds)
    best_value = func(best)

    for _ in range(iterations):
        candidate = random_point(bounds)
        value = func(candidate)

        if abs(best_value - value) < epsilon:
            break

        if value < best_value:
            best, best_value = candidate, value

    return best, best_value

def simulated_annealing(func, bounds, iterations=1000, temp=1000, cooling_rate=0.95, epsilon=1e-6):
    current = random_point(bounds)
    current_value = func(current)

    for _ in range(iterations):
        if temp < epsilon:
            break

        neighbor = [
            current[i] + random.uniform(-0.5, 0.5)
            for i in range(len(bounds))
        ]
        neighbor = clip(neighbor, bounds)
        neighbor_value = func(neighbor)

        delta = neighbor_value - current_value

        if delta < 0 or random.random() < math.exp(-delta / temp):
            current, current_value = neighbor, neighbor_value

        temp *= cooling_rate

    return current, current_value


if __name__ == "__main__":
    bounds = [(-5, 5), (-5, 5)]

    print("Hill Climbing:")
    hc_sol, hc_val = hill_climbing(sphere_function, bounds)
    print("Розв'язок:", hc_sol, "Значення:", hc_val)

    print("\nRandom Local Search:")
    rls_sol, rls_val = random_local_search(sphere_function, bounds)
    print("Розв'язок:", rls_sol, "Значення:", rls_val)

    print("\nSimulated Annealing:")
    sa_sol, sa_val = simulated_annealing(sphere_function, bounds)
    print("Розв'язок:", sa_sol, "Значення:", sa_val)
