
from soldier import Soldier
from battlefield import Battlefield


def select_unit(units, prompt):
    """Allow the player to select a living unit."""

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


def player_turn(soldiers, enemies, battlefield):
    """Allow the player to perform one action."""

    print("\n--- PLAYER TURN ---")

    soldier = select_unit(
        soldiers, "Select a soldier: "
    )

    if soldier is None:
        return

    while True:
        print(f"\nSelected: {soldier.name}")
        print("1. Move")
        print("2. Attack")
        print("3. Heal")
        print("4. Skip turn")

        action = input("Choose an action: ")

        if action == "1":
            try:
                row = int(input("Target row: "))
                col = int(input("Target column: "))

                target = (row, col)

                grid = battlefield.movement_grid(
                    soldiers, enemies, soldier
                )

                if soldier.move(target, grid):
                    print(f"Moved to {soldier.position}")
                    return

                print("Invalid move or blocked path.")

            except ValueError:
                print("Enter valid coordinates.")

        elif action == "2":
            enemy = select_unit(
                enemies, "Select an enemy: "
            )

            if enemy is not None:
                old_ammo = soldier.ammo

                print(soldier.attack(enemy))

                if soldier.ammo < old_ammo:
                    return

        elif action == "3":
            if soldier.soldier_type != "Medic":
                print("Only the Medic can heal.")
                continue

            teammate = select_unit(
                soldiers, "Select a teammate: "
            )

            if teammate is not None:
                old_health = teammate.health

                print(soldier.heal(teammate))

                if teammate.health > old_health:
                    return

        elif action == "4":
            print("Turn skipped.")
            return

        else:
            print("Invalid action.")


def display_status(soldiers, enemies, wave_number):
    """Display the current wave and unit information."""

    print(f"\n========== WAVE {wave_number}/5 ==========")

    print("\nYOUR SOLDIERS:")

    for soldier in soldiers:
        print(soldier)

    print("\nENEMIES:")

    for enemy in enemies:
        if enemy.health > 0:
            print(enemy)


def replenish_ammo(soldiers):
    """Restore ammunition for surviving soldiers."""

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
    """Run the main game loop.

    Primary author: Chukwuma Maduwuba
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
    print("Protect your soldiers and manage ammunition.")

    input("\nPress Enter to begin...")

    for wave_number in range(1, 6):

        enemies = spawn_wave(
            wave_number, battlefield, soldiers
        )

        print(f"\nWave {wave_number} has started!")

        while any(enemy.health > 0 for enemy in enemies):

            if not any(s.is_alive() for s in soldiers):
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

            if not any(e.health > 0 for e in enemies):
                break

            print("\n--- ENEMY TURN ---")

            enemy_turn(
                enemies, soldiers, battlefield
            )

            if not any(s.is_alive() for s in soldiers):
                print("\nGAME OVER!")
                print("All your soldiers were defeated.")
                return

        print(f"\nWave {wave_number} completed!")

        if wave_number < 5:
            replenish_ammo(soldiers)
            input("Press Enter for the next wave...")

    print("\n" + "=" * 35)
    print("              VICTORY!")
    print("     You survived all five waves!")
    print("=" * 35)


if __name__ == "__main__":
    from enemy import enemy_turn
    from waves import spawn_wave

    main(spawn_wave, enemy_turn)
