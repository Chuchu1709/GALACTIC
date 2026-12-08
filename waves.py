
import random
from enemy import Enemy

###############Finished By Linfeng Jiang (pls ignore the docstring in this file)####################)

def spawn_wave(wave_number, battlefield, soldiers):
    enemies = []
    positions = []

    num_enemies = wave_number + 1
    health = 30 + wave_number * 10
    damage = 5 + wave_number * 2

    # Enemies spawn in the first three rows
    for row in range(min(3, battlefield.rows)):
        for col in range(battlefield.cols):
            position = (row, col)

            if battlefield.is_open(position, soldiers, enemies):
                positions.append(position)

    for i in range(num_enemies):
        if not positions:
            break

        position = random.choice(positions)
        positions.remove(position)

        enemy = Enemy(
            f"Enemy {i + 1}",
            position,
            health,
            damage
        )

        enemies.append(enemy)

    return enemies
