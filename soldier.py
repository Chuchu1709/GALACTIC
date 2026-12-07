
from movement import find_best_move


class Soldier:
    """Represent a player-controlled soldier in Last Stand.

    Primary author: Chukwuma Maduwuba

    Attributes:
        name: Name of the soldier.
        soldier_type: Assault, Sniper, or Medic.
        position: Current position on the battlefield.
        health: Current health.
        max_health: Maximum health.
        damage: Damage dealt per attack.
        attack_range: Maximum attack distance.
        ammo: Remaining ammunition.
        symbol: Character displayed on the battlefield.
    """

    def __init__(self, name, soldier_type, position):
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
        """Return whether the soldier is alive."""
        return self.health > 0

    
    def move(self, target, battlefield):
        """Move up to three steps toward a target position."""

        if not self.is_alive():
            return False

        moved = False

        for step in range(3):

            next_position = find_best_move(
                self.position, target, battlefield
            )

            if next_position is None:
                break

            if next_position == self.position:
                break

            self.position = next_position
            moved = True

            if self.position == target:
                break

        return moved


    def attack(self, enemy):
        """Attack an enemy if it is within range."""

        if not self.is_alive():
            return "This soldier cannot attack."

        if enemy.health <= 0:
            return "This enemy is already defeated."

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

        return f"{self.name} dealt {self.damage} damage."

    def heal(self, teammate):
        """Restore health to a nearby teammate."""

        if self.soldier_type != "Medic":
            return "Only medics can heal."

        if not self.is_alive():
            return "This medic cannot heal."

        if teammate is self:
            return "Select another soldier."

        if not teammate.is_alive():
            return "Cannot heal a defeated soldier."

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
            teammate.max_health, teammate.health + 25
        )

        restored = teammate.health - old_health

        return f"{teammate.name} recovered {restored} health."

    def __str__(self):
        """Return the soldier's current status."""
        return (
            f"{self.name} ({self.soldier_type}) | "
            f"HP: {self.health}/{self.max_health} | "
            f"Ammo: {self.ammo} | "
            f"Position: {self.position}"
        )
