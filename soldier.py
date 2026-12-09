

"""Represent player-controlled soldiers in Last Stand.

Primary author: Chukwuma Maduwuba
"""


class Soldier:
    """Represent a soldier controlled by the player.

    Attributes:
        name (str): Name of the soldier.
        soldier_type (str): Assault, Sniper, or Medic.
        position (tuple): Current row and column.
        health (int): Current health.
        max_health (int): Maximum health.
        damage (int): Damage dealt per attack.
        attack_range (int): Maximum attack distance.
        ammo (int): Remaining ammunition.
        symbol (str): Character displayed on the battlefield.
    """

    def __init__(self, name, soldier_type, position):
        """Initialize a soldier with type-specific attributes.

        Args:
            name (str): Name of the soldier.
            soldier_type (str): Type of soldier.
            position (tuple): Starting row and column.

        Raises:
            ValueError: If the soldier type is invalid.
        """
        self.name = name
        self.soldier_type = soldier_type
        self.position = position

        if soldier_type == "Assault":
            self.health = 100
            self.damage = 25
            self.attack_range = 2
            self.ammo = 10
            self.symbol = "A"

        elif soldier_type == "Sniper":
            self.health = 75
            self.damage = 40
            self.attack_range = 4
            self.ammo = 6
            self.symbol = "S"

        elif soldier_type == "Medic":
            self.health = 80
            self.damage = 15
            self.attack_range = 1
            self.ammo = 8
            self.symbol = "M"

        else:
            raise ValueError("Invalid soldier type.")

        self.max_health = self.health

    def is_alive(self):
        """Determine whether the soldier is alive.

        Returns:
            bool: True if health is greater than zero.
        """
        return self.health > 0

    def move(self, direction, battlefield):
        """Move the soldier one square in a chosen direction.

        Args:
            direction (str): W, A, S, or D.
            battlefield (list): A 2D grid containing open
                and blocked positions.

        Returns:
            bool: True if movement succeeds, otherwise False.
        """
        if not self.is_alive():
            return False

        directions = {
            "w": (-1, 0),
            "a": (0, -1),
            "s": (1, 0),
            "d": (0, 1)
        }

        direction = direction.strip().lower()

        if direction not in directions:
            return False

        dr, dc = directions[direction]

        row = self.position[0] + dr
        col = self.position[1] + dc

        if not (0 <= row < len(battlefield)):
            return False

        if not (0 <= col < len(battlefield[row])):
            return False

        if battlefield[row][col] == 1:
            return False

        self.position = (row, col)

        return True

    def attack(self, enemy):
        """Attack an enemy within the soldier's attack range.

        Args:
            enemy (Enemy): The enemy being attacked.

        Returns:
            str: A message describing the attack result.
        """
        if not self.is_alive():
            return "This soldier has been defeated."

        if enemy.health <= 0:
            return "This enemy has already been defeated."

        if self.ammo <= 0:
            return "Not enough ammunition."

        distance = (
            abs(self.position[0] - enemy.position[0])
            + abs(self.position[1] - enemy.position[1])
        )

        if distance > self.attack_range:
            return "Enemy is out of range."

        enemy.health = max(0, enemy.health - self.damage)
        self.ammo -= 1

        if enemy.health == 0:
            return f"{self.name} defeated the enemy!"

        return (
            f"{self.name} dealt {self.damage} damage. "
            f"Enemy HP: {enemy.health}"
        )

    def heal(self, teammate):
        """Heal an injured teammate using the Medic.

        Args:
            teammate (Soldier): The soldier receiving healing.

        Returns:
            str: A message describing the healing result.
        """
        if not self.is_alive():
            return "This soldier has been defeated."

        if self.soldier_type != "Medic":
            return "Only the Medic can heal."

        if teammate is self:
            return "The Medic cannot heal itself."

        if not teammate.is_alive():
            return "Defeated soldiers cannot be healed."

        distance = (
            abs(self.position[0] - teammate.position[0])
            + abs(self.position[1] - teammate.position[1])
        )

        if distance > 1:
            return "Teammate is too far away."

        if teammate.health == teammate.max_health:
            return "Teammate already has full health."

        old_health = teammate.health

        teammate.health = min(
            teammate.max_health,
            teammate.health + 25
        )

        healed = teammate.health - old_health

        return f"{self.name} healed {teammate.name} for {healed} HP."

    def __str__(self):
     """Return a readable summary of the soldier's current status.

    Returns:
        str: The soldier's name, health, ammunition, damage,
            attack range, and position.
    """
     return (
        f"{self.name} | HP: {self.health}/{self.max_health} "
        f"| Ammo: {self.ammo} "
        f"| DMG: {self.damage} "
        f"| Range: {self.attack_range} "
        f"| Position: {self.position}"
    )
