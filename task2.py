import random
import math


# Визначення функції Сфери
def sphere_function(x):
    return sum(xi ** 2 for xi in x)


def _random_point(bounds):
    return [random.uniform(low, high) for (low, high) in bounds]


def _clamp(value, low, high):
    return max(low, min(value, high))


def _neighbor(point, bounds, step):
    candidate = []
    for i, (low, high) in enumerate(bounds):
        delta = random.uniform(-step, step)
        candidate.append(_clamp(point[i] + delta, low, high))
    return candidate


def _distance(a, b):
    return math.sqrt(sum((ai - bi) ** 2 for ai, bi in zip(a, b)))


# Hill Climbing
def hill_climbing(func, bounds, iterations=1000, epsilon=1e-6, neighbor_samples=20):
    current = _random_point(bounds)
    current_value = func(current)
    step = 0.1 * max(high - low for (low, high) in bounds)

    for _ in range(iterations):
        best_neighbor = None
        best_value = float('inf')

        for _ in range(neighbor_samples):
            candidate = _neighbor(current, bounds, step)
            candidate_value = func(candidate)
            if candidate_value < best_value:
                best_neighbor = candidate
                best_value = candidate_value

        if best_neighbor is None:
            break

        improvement = current_value - best_value
        move_distance = _distance(current, best_neighbor)

        if best_value < current_value:
            current = best_neighbor
            current_value = best_value
        else:
            break

        if improvement < epsilon or move_distance < epsilon:
            break

    return current, current_value


# Random Local Search
def random_local_search(func, bounds, iterations=1000, epsilon=1e-6):
    current = _random_point(bounds)
    current_value = func(current)
    best = list(current)
    best_value = current_value
    step = 0.1 * max(high - low for (low, high) in bounds)

    for _ in range(iterations):
        candidate = _neighbor(current, bounds, step)
        candidate_value = func(candidate)

        value_delta = abs(candidate_value - current_value)
        move_distance = _distance(current, candidate)

        if candidate_value < current_value:
            current = candidate
            current_value = candidate_value
            if current_value < best_value:
                best = list(current)
                best_value = current_value

        if value_delta < epsilon or move_distance < epsilon:
            break

    return best, best_value


# Simulated Annealing
def simulated_annealing(func, bounds, iterations=1000, temp=1000, cooling_rate=0.95, epsilon=1e-6):
    current = _random_point(bounds)
    current_value = func(current)
    best = list(current)
    best_value = current_value
    step = 0.1 * max(high - low for (low, high) in bounds)

    for _ in range(iterations):
        if temp < epsilon:
            break

        candidate = _neighbor(current, bounds, step)
        candidate_value = func(candidate)
        value_delta = abs(candidate_value - current_value)
        move_distance = _distance(current, candidate)
        delta = candidate_value - current_value

        if delta < 0 or random.random() < math.exp(-delta / temp):
            current = candidate
            current_value = candidate_value
            if current_value < best_value:
                best = list(current)
                best_value = current_value

        if value_delta < epsilon or move_distance < epsilon:
            break

        temp *= cooling_rate

    return best, best_value


if __name__ == "__main__":
    bounds = [(-5, 5), (-5, 5)]

    print("Hill Climbing:")
    hc_solution, hc_value = hill_climbing(sphere_function, bounds)
    print("Розв'язок:", hc_solution, "Значення:", hc_value)

    print("\nRandom Local Search:")
    rls_solution, rls_value = random_local_search(sphere_function, bounds)
    print("Розв'язок:", rls_solution, "Значення:", rls_value)

    print("\nSimulated Annealing:")
    sa_solution, sa_value = simulated_annealing(sphere_function, bounds)
    print("Розв'язок:", sa_solution, "Значення:", sa_value)
