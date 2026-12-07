
class Battlefield:
    """Represent the battlefield in Last Stand.

    Primary author: Chukwuma Maduwuba

    Attributes:
        rows: Number of battlefield rows.
        cols: Number of battlefield columns.
        grid: 2D list representing the battlefield.
    """

    def __init__(self, rows=8, cols=8):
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
        """Check whether a position is inside the battlefield."""

        row, col = position

        return (
            0 <= row < self.rows
            and 0 <= col < self.cols
        )

    def is_open(self, position, soldiers, enemies):
        """Check whether a position is available."""

        if not self.is_valid_position(position):
            return False

        row, col = position

        if self.grid[row][col] == 1:
            return False

        for unit in soldiers + enemies:
            if unit.health > 0 and unit.position == position:
                return False

        return True

    def movement_grid(self, soldiers, enemies, moving_unit):
        """Create a grid that prevents units from overlapping."""

        grid = [row.copy() for row in self.grid]

        for unit in soldiers + enemies:
            if unit is moving_unit or unit.health <= 0:
                continue

            row, col = unit.position
            grid[row][col] = 1

        return grid

    def display(self, soldiers, enemies):
        """Display obstacles, soldiers, and enemies."""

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

        print("\n========== LAST STAND ==========\n")

        print("   " + " ".join(
            str(col) for col in range(self.cols)
        ))

        for row in range(self.rows):
            print(f"{row}  " + " ".join(display_grid[row]))

        print("\nA = Assault | S = Sniper | M = Medic")
        print("E = Enemy | # = Obstacle | . = Open")
