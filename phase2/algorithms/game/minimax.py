from time import perf_counter
from math import inf

from phase2.common.grid import get_neighbors, OBSTACLE
from phase2.common.heuristics import manhattan_distance


WIN_REWARD = 10000
LOSS_PENALTY = -10000
TRAPPED_PENALTY = -9000


def minimax_search(
    grid,
    robot_start,
    adversary_start,
    goal,
    max_depth=4
):
    """
    Run depth-limited Minimax for adversarial robot path planning.

    MAX represents the robot.
    MIN represents the adversary.

    Depth counts individual moves by either player.
    """

    if max_depth < 0:
        raise ValueError("max_depth cannot be negative.")

    if not grid or not grid[0]:
        raise ValueError("Grid cannot be empty.")

    def is_walkable(position):
        row, col = position

        return (
            0 <= row < len(grid)
            and 0 <= col < len(grid[0])
            and grid[row][col] != OBSTACLE
        )

    if not is_walkable(robot_start):
        raise ValueError("Robot start is invalid or blocked.")

    if not is_walkable(adversary_start):
        raise ValueError("Adversary start is invalid or blocked.")

    if not is_walkable(goal):
        raise ValueError("Goal is invalid or blocked.")

    if robot_start == adversary_start:
        raise ValueError("Robot and adversary cannot start together.")

    start_time = perf_counter()

    nodes_generated = 1
    nodes_expanded = 0
    evaluations = 0

    expansion_order = []

    def evaluate_state(robot_pos, adversary_pos, robot_cost):
        """
        Evaluate a non-terminal state.

        Higher values are better for the robot.
        """

        goal_distance = manhattan_distance(
            robot_pos, goal
        )

        adversary_distance = manhattan_distance(
            robot_pos, adversary_pos
        )

        return (
            -10 * goal_distance
            + 2 * adversary_distance
            - robot_cost
        )

    def minimax(
        robot_pos,
        adversary_pos,
        turn,
        depth,
        robot_cost
    ):
        nonlocal nodes_generated
        nonlocal nodes_expanded
        nonlocal evaluations

        # Terminal state: Robot is captured.
        if robot_pos == adversary_pos:
            return LOSS_PENALTY - robot_cost, [], "captured"

        # Terminal state: Robot reached the Goal.
        if robot_pos == goal:
            return WIN_REWARD - robot_cost, [], "robot_reaches_goal"

        # Depth limit reached.
        if depth == 0:

            evaluations += 1

            score = evaluate_state(
                robot_pos,
                adversary_pos,
                robot_cost
            )

            return score, [], "depth_limit"

        expansion_order.append(
            (robot_pos, adversary_pos, turn)
        )

        nodes_expanded += 1

        # MAX turn: Robot chooses the highest utility.
        if turn == "MAX":

            neighbors = get_neighbors(grid, robot_pos)

            if not neighbors:
                return (
                    TRAPPED_PENALTY - robot_cost,
                    [],
                    "robot_trapped"
                )

            best_score = -inf
            best_line = []
            best_outcome = "depth_limit"

            for next_robot, step_cost in neighbors:

                nodes_generated += 1

                new_cost = robot_cost + step_cost

                action = {
                    "player": "MAX",
                    "action": "move",
                    "from": robot_pos,
                    "to": next_robot
                }

                # Moving onto the adversary means capture.
                if next_robot == adversary_pos:

                    score = LOSS_PENALTY - new_cost
                    child_line = []
                    outcome = "captured"

                # Reaching the Goal means an immediate win.
                elif next_robot == goal:

                    score = WIN_REWARD - new_cost
                    child_line = []
                    outcome = "robot_reaches_goal"

                else:

                    score, child_line, outcome = minimax(
                        next_robot,
                        adversary_pos,
                        "MIN",
                        depth - 1,
                        new_cost
                    )

                if score > best_score:

                    best_score = score
                    best_line = [action] + child_line
                    best_outcome = outcome

            return best_score, best_line, best_outcome

        # MIN turn: Adversary chooses the lowest utility.
        else:

            neighbors = get_neighbors(grid, adversary_pos)

            # An adversary with no legal moves skips its turn.
            if not neighbors:

                nodes_generated += 1

                score, child_line, outcome = minimax(
                    robot_pos,
                    adversary_pos,
                    "MAX",
                    depth - 1,
                    robot_cost
                )

                pass_action = {
                    "player": "MIN",
                    "action": "pass",
                    "from": adversary_pos,
                    "to": adversary_pos
                }

                return score, [pass_action] + child_line, outcome

            best_score = inf
            best_line = []
            best_outcome = "depth_limit"

            for next_adversary, step_cost in neighbors:

                nodes_generated += 1

                action = {
                    "player": "MIN",
                    "action": "move",
                    "from": adversary_pos,
                    "to": next_adversary
                }

                # Adversary entering the Robot's cell captures it.
                if next_adversary == robot_pos:

                    score = LOSS_PENALTY - robot_cost
                    child_line = []
                    outcome = "captured"

                else:

                    score, child_line, outcome = minimax(
                        robot_pos,
                        next_adversary,
                        "MAX",
                        depth - 1,
                        robot_cost
                    )

                if score < best_score:

                    best_score = score
                    best_line = [action] + child_line
                    best_outcome = outcome

            return best_score, best_line, best_outcome

    # Start the game with MAX (Robot).
    utility, principal_variation, outcome = minimax(
        robot_start,
        adversary_start,
        "MAX",
        max_depth,
        0
    )

    running_time = perf_counter() - start_time

    # Extract the Robot's positions along the selected game line.
    robot_path = [robot_start]

    for action in principal_variation:

        if (
            action["player"] == "MAX"
            and action["action"] == "move"
        ):
            robot_path.append(action["to"])

    robot_cost = sum(
        grid[row][col]
        for row, col in robot_path[1:]
    )

    chosen_action = None

    if principal_variation:
        chosen_action = principal_variation[0]["to"]

    success = outcome == "robot_reaches_goal"

    return {
        "algorithm": "Minimax",
        "success": success,
        "path": robot_path if success else None,
        "path_cost": robot_cost if success else None,
        "moves": len(robot_path) - 1 if success else None,
        "nodes_generated": nodes_generated,
        "nodes_expanded": nodes_expanded,
        "max_frontier_size": None,
        "running_time": running_time,
        "expansion_order": expansion_order,
        "iterations": None,
        "evaluations": evaluations,
        "population_size": None,
        "seed": None,
        "details": {
            "outcome": outcome,
            "utility": utility,
            "max_depth": max_depth,
            "robot_start": robot_start,
            "adversary_start": adversary_start,
            "goal": goal,
            "chosen_action": chosen_action,
            "robot_path_along_variation": robot_path,
            "robot_cost_along_variation": robot_cost,
            "principal_variation": principal_variation,
            "evaluation_formula": (
                "-10 * distance_to_goal "
                "+ 2 * distance_from_adversary "
                "- robot_cost"
            )
        }
    }


