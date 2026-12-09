
"""Manage the battlefield and unit positions in Last Stand.

Primary author: Chukwuma Maduwuba
"""


class Battlefield:
    """Represent the battlefield where combat takes place.

    Attributes:
        rows (int): Number of rows in the battlefield.
        cols (int): Number of columns in the battlefield.
        grid (list): A 2D list where 0 represents an open
            square and 1 represents an obstacle.
    """

    def __init__(self, rows=8, cols=8):
        """Initialize the battlefield with obstacles.

        Args:
            rows (int): Number of rows.
            cols (int): Number of columns.
        """
        self.rows = rows
        self.cols = cols

        self.grid = [
            [0 for col in range(cols)]
            for row in range(rows)
        ]

        obstacles = [
            (1, 3),
            (2, 3),
            (3, 3),
            (4, 5),
            (5, 5),
            (6, 2)
        ]

        for row, col in obstacles:
            if self.is_valid_position((row, col)):
                self.grid[row][col] = 1

    def is_valid_position(self, position):
        """Check whether a position is inside the battlefield.

        Args:
            position (tuple): Row and column to check.

        Returns:
            bool: True if the position is within bounds.
        """
        row, col = position

        return (
            0 <= row < self.rows
            and 0 <= col < self.cols
        )

    def is_open(self, position, soldiers, enemies):
        """Check whether a position is available for movement.

        Args:
            position (tuple): Row and column to check.
            soldiers (list): Player-controlled soldiers.
            enemies (list): Enemy units.

        Returns:
            bool: True if the position is valid and unoccupied.
        """
        if not self.is_valid_position(position):
            return False

        row, col = position

        if self.grid[row][col] == 1:
            return False

        for soldier in soldiers:
            if soldier.health > 0:
                if soldier.position == position:
                    return False

        for enemy in enemies:
            if enemy.health > 0:
                if enemy.position == position:
                    return False

        return True

    def movement_grid(self, soldiers, enemies, moving_unit):
        """Create a grid containing obstacles and occupied squares.

        Args:
            soldiers (list): Player-controlled soldiers.
            enemies (list): Enemy units.
            moving_unit (object): The unit attempting to move.

        Returns:
            list: A copy of the grid with occupied squares
                marked as blocked, excluding the moving unit.
        """
        grid = [row.copy() for row in self.grid]

        for unit in soldiers + enemies:
            if unit is not moving_unit and unit.health > 0:
                row, col = unit.position
                grid[row][col] = 1

        return grid

    def display(self, soldiers, enemies):
        """Display the battlefield and all living units.

        Args:
            soldiers (list): Player-controlled soldiers.
            enemies (list): Enemy units.
        """
        display_grid = []

        for row in self.grid:
            display_row = []

            for cell in row:
                if cell == 1:
                    display_row.append("#")
                else:
                    display_row.append(".")

            display_grid.append(display_row)

        for soldier in soldiers:
            if soldier.health > 0:
                row, col = soldier.position
                display_grid[row][col] = soldier.symbol

        for enemy in enemies:
            if enemy.health > 0:
                row, col = enemy.position
                display_grid[row][col] = "E"

        print("\n    " + " ".join(
            str(col) for col in range(self.cols)
        ))

        for row in range(self.rows):
            print(
                f"{row}   " + " ".join(display_grid[row])
            )

        print("\nLegend:")
        print("A = Assault")
        print("S = Sniper")
        print("M = Medic")
        print("E = Enemy")
        print("# = Obstacle")
        print(". = Open space")

