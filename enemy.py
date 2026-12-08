
from movement import find_best_move

###############Finished By Linfeng Jiang (pls ignore the docstring in this file)####################)


class Enemy:
    def __init__(self, name, position, health, damage, attack_range=1):
        self.name = name
        self.position = position
        self.health = health
        self.damage = damage
        self.attack_range = attack_range

    def is_alive(self):
        return self.health > 0

    def distance(self, soldier):
        row_distance = abs(self.position[0] - soldier.position[0])
        col_distance = abs(self.position[1] - soldier.position[1])

        return row_distance + col_distance

    def select_target(self, soldiers):
        target = None
        min_distance = float("inf")

        for soldier in soldiers:
            if soldier.is_alive():
                distance = self.distance(soldier)

                if distance < min_distance:
                    target = soldier
                    min_distance = distance

        return target

    def attack(self, soldier):
        if not self.is_alive() or not soldier.is_alive():
            return False

        if self.distance(soldier) > self.attack_range:
            return False

        soldier.health = max(0, soldier.health - self.damage)

        print(f"{self.name} attacked {soldier.name}")
        print(f"{soldier.name} has {soldier.health} HP left")

        return True

    def move(self, target, battlefield, soldiers, enemies):
        grid = battlefield.movement_grid(soldiers, enemies, self)

        row, col = target.position

        # Find an available position next to the target
        positions = [
            (row - 1, col),
            (row + 1, col),
            (row, col - 1),
            (row, col + 1)
        ]

        best_move = None
        min_distance = float("inf")

        for position in positions:
            if not battlefield.is_open(position, soldiers, enemies):
                continue

            next_position = find_best_move(
                self.position, position, grid
            )

            if next_position is None:
                continue

            distance = (
                abs(next_position[0] - row)
                + abs(next_position[1] - col)
            )

            if distance < min_distance:
                best_move = next_position
                min_distance = distance

        if best_move is None:
            return False

        self.position = best_move
        print(f"{self.name} moved to {self.position}")

        return True

    def __str__(self):
        return f"{self.name} | HP: {self.health} | Position: {self.position}"


def enemy_turn(enemies, soldiers, battlefield):
    for enemy in enemies:
        if not enemy.is_alive():
            continue

        target = enemy.select_target(soldiers)

        if target is None:
            return

        if enemy.distance(target) <= enemy.attack_range:
            enemy.attack(target)
        else:
            enemy.move(target, battlefield, soldiers, enemies)
