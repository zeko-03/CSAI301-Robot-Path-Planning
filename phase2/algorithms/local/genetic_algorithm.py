
import math
import random
import time

from phase2.common.grid import get_neighbors, OBSTACLE
from phase2.common.heuristics import manhattan_distance
from phase2.common.metrics import make_result


DIRECTIONS = [
    (-1, 0),  # Up
    (1, 0),   # Down
    (0, -1),  # Left
    (0, 1)    # Right
]

DIRECTION_TO_GENE = {
    direction: index
    for index, direction in enumerate(DIRECTIONS)
}


def genetic_algorithm(
    grid,
    start,
    goal,
    heuristic=manhattan_distance,
    population_size=50,
    generations=200,
    mutation_rate=0.05,
    crossover_rate=0.8,
    max_path_length=160,
    seed=None
):
    """Find a path using a Genetic Algorithm."""

    start_time = time.perf_counter()
    rng = random.Random(seed)


    if population_size < 2:
        raise ValueError("Population size must be at least 2.")

    if generations < 0:
        raise ValueError("Generations cannot be negative.")

    if not 0 <= mutation_rate <= 1:
        raise ValueError("Mutation rate must be between 0 and 1.")

    if not 0 <= crossover_rate <= 1:
        raise ValueError("Crossover rate must be between 0 and 1.")

    if max_path_length < 0:
        raise ValueError("Maximum path length cannot be negative.")


    def is_valid_position(position):

        if not grid or not grid[0]:
            return False

        row, col = position

        return (
            0 <= row < len(grid)
            and 0 <= col < len(grid[row])
            and grid[row][col] != OBSTACLE
        )


    if not is_valid_position(start) or not is_valid_position(goal):

        return make_result(
            algorithm="Genetic Algorithm",
            path=None,
            path_cost=None,
            running_time=time.perf_counter() - start_time,
            nodes_generated=None,
            nodes_expanded=None,
            max_frontier_size=None,
            expansion_order=None,
            iterations=0,
            evaluations=0,
            population_size=population_size,
            seed=seed,
            details={"stop_reason": "invalid_start_or_goal"}
        )

    if start == goal:

        return make_result(
            algorithm="Genetic Algorithm",
            path=[start],
            path_cost=0,
            running_time=time.perf_counter() - start_time,
            iterations=0,
            evaluations=0,
            population_size=population_size,
            seed=seed,
            details={"stop_reason": "goal_reached"}
        )

    def decode_chromosome(chromosome):

        current = start
        path = [start]

        path_cost = 0
        invalid_moves = 0

        for gene in chromosome:

            if current == goal:
                break


            dr, dc = DIRECTIONS[gene]

            next_state = (
                current[0] + dr,
                current[1] + dc
            )


            neighbor_costs = dict(
                get_neighbors(grid, current)
            )

            if next_state in neighbor_costs:

                current = next_state
                path.append(current)


                path_cost += neighbor_costs[current]

            else:

                invalid_moves += 1

        success = current == goal

        return {
            "success": success,
            "path": path,
            "path_cost": path_cost,
            "moves": len(path) - 1,
            "invalid_moves": invalid_moves,
            "final_state": current,
            "final_heuristic": heuristic(current, goal)
        }


    evaluations = 0

    def calculate_fitness(chromosome):

        nonlocal evaluations
        evaluations += 1

        result = decode_chromosome(chromosome)

        if result["success"]:


            fitness = (
                1000000
                - result["path_cost"] * 100
                - result["moves"]
            )

        else:


            fitness = -(
                result["final_heuristic"] * 1000
                + result["invalid_moves"] * 20
                + result["path_cost"]
                + result["moves"] * 0.1
            )

        return fitness, result


    def create_chromosome():

        current = start
        visited = {start}

        chromosome = []

        for _ in range(max_path_length):

            if current == goal:
                break

            neighbors = get_neighbors(grid, current)

            if not neighbors:
                break


            neighbor_heuristics = [
                heuristic(next_state, goal)
                for next_state, step_cost in neighbors
            ]

            minimum_heuristic = min(neighbor_heuristics)

            weights = []

            for (next_state, step_cost), next_heuristic in zip(
                neighbors,
                neighbor_heuristics
            ):

                revisit_penalty = (
                    2.5 if next_state in visited else 0
                )

                terrain_penalty = 0.25 * (step_cost - 1)

                weight = math.exp(
                    -0.8 * (next_heuristic - minimum_heuristic)
                    - terrain_penalty
                    - revisit_penalty
                )

                weights.append(weight)

            next_state, step_cost = rng.choices(
                neighbors,
                weights=weights,
                k=1
            )[0]

            direction = (
                next_state[0] - current[0],
                next_state[1] - current[1]
            )

            chromosome.append(
                DIRECTION_TO_GENE[direction]
            )

            current = next_state
            visited.add(current)


        while len(chromosome) < max_path_length:

            chromosome.append(
                rng.randrange(len(DIRECTIONS))
            )

        return chromosome


    population = [
        create_chromosome()
        for _ in range(population_size)
    ]

    best_success = None
    best_partial = None

    for generation in range(generations + 1):

        evaluated_population = []

        for chromosome in population:

            fitness, result = calculate_fitness(chromosome)

            evaluated_population.append(
                (fitness, chromosome, result)
            )

            if result["success"]:


                key = (
                    result["path_cost"],
                    result["moves"]
                )

                if best_success is None or key < best_success[0]:

                    best_success = (
                        key,
                        result["path"][:],
                        result["invalid_moves"]
                    )

            else:

                key = (
                    result["final_heuristic"],
                    result["invalid_moves"],
                    result["path_cost"],
                    result["moves"]
                )

                if best_partial is None or key < best_partial[0]:

                    best_partial = (
                        key,
                        result["path"][:],
                        result["final_heuristic"],
                        result["path_cost"],
                        result["invalid_moves"]
                    )

        evaluated_population.sort(
            key=lambda item: item[0],
            reverse=True
        )

        if generation == generations:
            break

        elite_count = max(1, population_size // 10)

        next_population = [
            chromosome[:]
            for fitness, chromosome, result
            in evaluated_population[:elite_count]
        ]

        def select_parent():

            candidates = rng.sample(
                evaluated_population,
                min(3, len(evaluated_population))
            )

            winner = max(
                candidates,
                key=lambda item: item[0]
            )

            return winner[1]

        while len(next_population) < population_size:

            parent1 = select_parent()
            parent2 = select_parent()

            if (
                max_path_length > 1
                and rng.random() < crossover_rate
            ):

                crossover_point = rng.randint(
                    1,
                    max_path_length - 1
                )

                child = (
                    parent1[:crossover_point]
                    + parent2[crossover_point:]
                )

            else:
                child = parent1[:]


            for index in range(max_path_length):

                if rng.random() < mutation_rate:

                    child[index] = rng.randrange(
                        len(DIRECTIONS)
                    )

            next_population.append(child)

        population = next_population

    if best_success is not None:

        result_path = best_success[1]

        result_cost = best_success[0][0]

        stop_reason = "goal_reached"

    else:

        result_path = None
        result_cost = None

        stop_reason = "generations_completed"

    running_time = time.perf_counter() - start_time

    return make_result(
        algorithm="Genetic Algorithm",
        path=result_path,
        path_cost=result_cost,
        running_time=running_time,
        nodes_generated=None,
        nodes_expanded=None,
        max_frontier_size=None,
        expansion_order=None,
        iterations=generations,
        evaluations=evaluations,
        population_size=population_size,
        seed=seed,
        details={
            "stop_reason": stop_reason,
            "best_partial_path": (
                None if best_success is not None
                else best_partial[1]
            ),
            "best_partial_heuristic": (
                None if best_success is not None
                else best_partial[2]
            ),
            "best_partial_cost": (
                None if best_success is not None
                else best_partial[3]
            ),
            "successful_path_invalid_moves": (
                best_success[2] if best_success is not None else None
            ),
            "elite_count": max(1, population_size // 10),
            "selection": "tournament",
            "crossover": "one_point",
            "initialization": "heuristic_guided_random_walk",
            "evaluation_definition": "one fitness evaluation per chromosome"
        }
    )
