
"""Provide BFS pathfinding for the Last Stand game.

Primary author: Chukwuma Maduwuba
"""


def find_best_move(start, target, battlefield):
    """Find the next position on the shortest path to a target.

    Uses breadth-first search to navigate around obstacles.

    Args:
        start (tuple): Current row and column.
        target (tuple): Destination row and column.
        battlefield (list): A 2D list where 0 represents
            an open square and 1 represents a blocked square.

    Returns:
        tuple or None: The next position toward the target,
            or None if no valid path exists.
    """
    if not battlefield or not battlefield[0]:
        return None

    rows = len(battlefield)
    cols = len(battlefield[0])

    for row, col in (start, target):
        if not (0 <= row < rows and 0 <= col < cols):
            return None

        if battlefield[row][col] == 1:
            return None

    if start == target:
        return start

    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    queue = [start]
    visited = {start}
    previous = {}

    while queue:
        current = queue.pop(0)

        if current == target:
            break

        for dr, dc in directions:
            new_row = current[0] + dr
            new_col = current[1] + dc

            next_position = (new_row, new_col)

            if not (0 <= new_row < rows
                    and 0 <= new_col < cols):
                continue

            if battlefield[new_row][new_col] == 1:
                continue

            if next_position in visited:
                continue

            visited.add(next_position)
            previous[next_position] = current
            queue.append(next_position)

    if target not in visited:
        return None

    position = target

    while previous[position] != start:
        position = previous[position]

    return position


if __name__ == "__main__":
    battlefield = [
        [0, 0, 0, 0, 0],
        [0, 1, 1, 1, 0],
        [0, 0, 0, 1, 0],
        [0, 1, 0, 0, 0],
        [0, 0, 0, 0, 0]
    ]

    start = (2, 0)
    target = (2, 4)

    first_move = find_best_move(
        start, target, battlefield
    )

    print(f"First move: {first_move}")

    if first_move is not None:
        second_move = find_best_move(
            first_move, target, battlefield
        )

        print(f"Second move: {second_move}")
