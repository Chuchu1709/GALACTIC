
"""Test the core gameplay mechanics of Last Stand."""

from soldier import Soldier
from battlefield import Battlefield
from movement import find_best_move


def test_movement():
    """Test valid manual movement."""
    battlefield = Battlefield()
    soldier = Soldier("Assault", "Assault", (7, 2))

    assert soldier.move("a", battlefield.grid)
    assert soldier.position == (7, 1)

    assert soldier.move("w", battlefield.grid)
    assert soldier.position == (6, 1)


def test_obstacle():
    """Test that soldiers cannot move through obstacles."""
    battlefield = Battlefield()
    soldier = Soldier("Assault", "Assault", (7, 2))

    assert not soldier.move("w", battlefield.grid)
    assert soldier.position == (7, 2)


def test_boundary():
    """Test that soldiers cannot leave the battlefield."""
    battlefield = Battlefield()
    soldier = Soldier("Assault", "Assault", (7, 0))

    assert not soldier.move("s", battlefield.grid)
    assert not soldier.move("a", battlefield.grid)
    assert soldier.position == (7, 0)


def test_occupied_position():
    """Test that soldiers cannot move onto other soldiers."""
    battlefield = Battlefield()

    assault = Soldier("Assault", "Assault", (7, 2))
    sniper = Soldier("Sniper", "Sniper", (7, 3))

    soldiers = [assault, sniper]

    grid = battlefield.movement_grid(
        soldiers, [], assault
    )

    assert not assault.move("d", grid)
    assert assault.position == (7, 2)


def test_attack():
    """Test attack damage and ammunition consumption."""
    assault = Soldier("Assault", "Assault", (4, 2))
    target = Soldier("Target", "Assault", (4, 3))

    assault.attack(target)

    assert target.health == 75
    assert assault.ammo == 9


def test_attack_range():
    """Test that out-of-range attacks cause no damage."""
    assault = Soldier("Assault", "Assault", (7, 2))
    target = Soldier("Target", "Assault", (0, 0))

    assault.attack(target)

    assert target.health == 100
    assert assault.ammo == 10


def test_healing():
    """Test that the Medic restores a teammate's health."""
    medic = Soldier("Medic", "Medic", (7, 4))
    sniper = Soldier("Sniper", "Sniper", (7, 3))

    sniper.health = 40

    medic.heal(sniper)

    assert sniper.health == 65


def test_healing_limit():
    """Test that healing cannot exceed maximum health."""
    medic = Soldier("Medic", "Medic", (7, 4))
    sniper = Soldier("Sniper", "Sniper", (7, 3))

    sniper.health = 70

    medic.heal(sniper)

    assert sniper.health == 75


def test_pathfinding():
    """Test that BFS finds a path around an obstacle."""
    battlefield = Battlefield()

    next_position = find_best_move(
        (7, 2), (5, 2), battlefield.grid
    )

    assert next_position == (7, 1)


def test_blocked_path():
    """Test that BFS returns None when no path exists."""
    grid = [
        [0, 1, 0],
        [0, 1, 0],
        [0, 1, 0]
    ]

    assert find_best_move((0, 0), (0, 2), grid) is None


if __name__ == "__main__":
    test_movement()
    print("Movement test passed.")

    test_obstacle()
    print("Obstacle test passed.")

    test_boundary()
    print("Boundary test passed.")

    test_occupied_position()
    print("Occupied position test passed.")

    test_attack()
    print("Attack test passed.")

    test_attack_range()
    print("Attack range test passed.")

    test_healing()
    print("Healing test passed.")

    test_healing_limit()
    print("Healing limit test passed.")

    test_pathfinding()
    print("BFS pathfinding test passed.")

    test_blocked_path()
    print("Blocked path test passed.")

    print("\nAll 10 tests passed successfully!")

