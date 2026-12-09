
"""Run the Last Stand turn-based tactical defense game.

Primary author: Chukwuma Maduwuba
"""

from soldier import Soldier
from battlefield import Battlefield


def select_unit(units, prompt):
    """Allow the player to select a living unit.

    Args:
        units (list): Soldiers or enemies available for selection.
        prompt (str): Message requesting the player's selection.

    Returns:
        object or None: The selected unit, or None if no
            living units are available.
    """
    living_units = [
        unit for unit in units if unit.health > 0
    ]

    if not living_units:
        return None

    for number, unit in enumerate(living_units, start=1):
        print(f"{number}. {unit}")

    while True:
        try:
            choice = int(input(prompt))

            if 1 <= choice <= len(living_units):
                return living_units[choice - 1]

            print("Invalid selection.")

        except ValueError:
            print("Please enter a number.")


def manual_movement(soldier, soldiers, enemies, battlefield):
    """Manage movement and combat during a soldier's turn.

    Allow the selected soldier to move up to three spaces,
    attack an enemy, heal a teammate, or end the turn.

    Args:
        soldier (Soldier): The selected soldier.
        soldiers (list): The player's soldiers.
        enemies (list): The current enemies.
        battlefield (Battlefield): The game battlefield.

    Returns:
        bool: True when the soldier's turn is complete.
    """
    moves_remaining = 3

    while True:
        battlefield.display(soldiers, enemies)

        print(f"\nSelected soldier: {soldier.name}")
        print(f"Position: {soldier.position}")
        print(f"Moves remaining: {moves_remaining}")
        print(f"Attack range: {soldier.attack_range}")
        print(f"Damage: {soldier.damage}")
        print(f"Ammo: {soldier.ammo}")

        print("\nCONTROLS")
        print("W - Move up")
        print("A - Move left")
        print("S - Move down")
        print("D - Move right")
        print("F - Attack enemy")

        if soldier.soldier_type == "Medic":
            print("H - Heal teammate")

        print("X - End turn")

        action = input("\nEnter action: ").strip().lower()

        if action in ("w", "a", "s", "d"):
            if moves_remaining == 0:
                print("You have no movements remaining.")
                continue

            grid = battlefield.movement_grid(
                soldiers, enemies, soldier
            )

            if soldier.move(action, grid):
                moves_remaining -= 1
                print(f"Moved to {soldier.position}")
            else:
                print("Invalid direction or blocked position.")

        elif action == "f":
            living_enemies = [
                enemy for enemy in enemies
                if enemy.is_alive()
            ]

            if not living_enemies:
                print("There are no enemies left.")
                return True

            target = select_unit(
                living_enemies, "Select an enemy to attack: "
            )

            previous_ammo = soldier.ammo

            print(soldier.attack(target))

            if soldier.ammo < previous_ammo:
                return True

        elif action == "h":
            if soldier.soldier_type != "Medic":
                print("Only the Medic can heal teammates.")
                continue

            teammates = [
                teammate for teammate in soldiers
                if teammate.is_alive() and teammate is not soldier
            ]

            if not teammates:
                print("There are no teammates available to heal.")
                continue

            target = select_unit(
                teammates, "Select a teammate to heal: "
            )

            previous_health = target.health

            print(soldier.heal(target))

            if target.health > previous_health:
                return True

        elif action == "x":
            print("Turn completed.")
            return True

        else:
            print("Invalid action. Please try again.")


def player_turn(soldiers, enemies, battlefield):
    """Allow the player to select and control a living soldier.

    Args:
        soldiers (list): The player's soldiers.
        enemies (list): The current enemies.
        battlefield (Battlefield): The game battlefield.
    """
    living_soldiers = [
        soldier for soldier in soldiers
        if soldier.is_alive()
    ]

    if not living_soldiers:
        return

    soldier = select_unit(
        living_soldiers, "Select a soldier: "
    )

    manual_movement(
        soldier, soldiers, enemies, battlefield
    )


def display_status(soldiers, enemies, wave_number):
    """Display the current wave and unit statistics.

    Args:
        soldiers (list): Player-controlled soldiers.
        enemies (list): Enemy units.
        wave_number (int): Current wave number.
    """
    print(f"\n========== WAVE {wave_number}/5 ==========")

    print("\nYOUR SOLDIERS:")

    for soldier in soldiers:
        print(soldier)

    print("\nENEMIES:")

    for enemy in enemies:
        if enemy.health > 0:
            print(enemy)


def replenish_ammo(soldiers):
    """Restore ammunition for surviving soldiers.

    Args:
        soldiers (list): Player-controlled soldiers.
    """
    ammo_limits = {
        "Assault": 10,
        "Sniper": 6,
        "Medic": 8
    }

    for soldier in soldiers:
        if soldier.is_alive():
            soldier.ammo = ammo_limits[
                soldier.soldier_type
            ]

    print("Ammunition replenished!")


def main(spawn_wave, enemy_turn):
    """Run the main game loop for five waves.

    Args:
        spawn_wave (function): Function that creates enemies
            for the current wave.
        enemy_turn (function): Function that controls enemy
            movement and attacks.
    """
    battlefield = Battlefield()

    soldiers = [
        Soldier("Assault", "Assault", (7, 2)),
        Soldier("Sniper", "Sniper", (7, 3)),
        Soldier("Medic", "Medic", (7, 4))
    ]

    print("=" * 35)
    print("       WELCOME TO LAST STAND")
    print("=" * 35)

    print("Survive five waves of enemies!")
    print("Protect your soldiers.")
    print("Manage your health and ammunition.")

    input("\nPress Enter to begin...")

    for wave_number in range(1, 6):
        enemies = spawn_wave(
            wave_number, battlefield, soldiers
        )

        print(f"\nWave {wave_number} has started!")

        while any(enemy.health > 0 for enemy in enemies):

            if not any(
                soldier.is_alive() for soldier in soldiers
            ):
                print("\nGAME OVER!")
                print("All your soldiers were defeated.")
                return

            battlefield.display(soldiers, enemies)

            display_status(
                soldiers, enemies, wave_number
            )

            player_turn(
                soldiers, enemies, battlefield
            )

            if not any(
                enemy.health > 0 for enemy in enemies
            ):
                break

            print("\n--- ENEMY TURN ---")

            enemy_turn(
                enemies, soldiers, battlefield
            )

            if not any(
                soldier.is_alive() for soldier in soldiers
            ):
                print("\nGAME OVER!")
                print("All your soldiers were defeated.")
                return

        print(f"\nWave {wave_number} completed!")

        if wave_number < 5:
            replenish_ammo(soldiers)

            input(
                "Press Enter for the next wave..."
            )

    print("\n" + "=" * 35)
    print("              VICTORY!")
    print("     You survived all five waves!")
    print("=" * 35)


if __name__ == "__main__":
    from enemy import enemy_turn
    from waves import spawn_wave

    main(spawn_wave, enemy_turn)
