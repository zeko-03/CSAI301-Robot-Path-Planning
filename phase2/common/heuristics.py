from math import sqrt


def manhattan_distance(state, goal):
    """Calculate Manhattan distance between two grid positions."""
    row_distance = abs(state[0] - goal[0])
    col_distance = abs(state[1] - goal[1])

    return row_distance + col_distance


def euclidean_distance(state, goal):
    """Calculate Euclidean distance between two grid positions."""
    row_distance = state[0] - goal[0]
    col_distance = state[1] - goal[1]

    return sqrt(row_distance ** 2 + col_distance ** 2)
