# Last Stand

## INST326 Final Project — Fall 2026

### Group Members

- Chukwuma Maduwuba
- Linfeng Jiang

## Project Description

Last Stand is a turn-based tactical strategy game developed in Python. The player controls three soldiers on an 8-by-8 battlefield and must survive five increasingly difficult waves of enemies.

Each soldier has different abilities, health, damage, ammunition, and attack range. Players must strategically manage their soldiers, navigate obstacles, attack enemies, and heal injured teammates to survive.

The game uses Breadth-First Search (BFS) to help enemies navigate the battlefield while avoiding obstacles and occupied positions.

## Installation and Execution

The game requires Python 3 and runs directly in the terminal. No additional third-party packages are required.

Clone the repository:

```bash
git clone https://github.com/Chuchu1709/GALACTIC.git
```

Navigate to the project directory:

```bash
cd GALACTIC
```

Start the game:

```bash
python main.py
```

## How to Play

The objective is to defeat all enemies across five waves while keeping at least one soldier alive.

During each turn, the player selects a living soldier. The selected soldier can move up to three spaces and perform an attack or healing action.

Players can attack before moving, during movement, or after completing all three movements. A successful attack or healing action ends the player's turn.

After the player's turn, the enemies automatically move or attack. Ammunition is replenished between waves.

### Game Controls

| Key | Action |
|---|---|
| W | Move up |
| A | Move left |
| S | Move down |
| D | Move right |
| F | Attack an enemy |
| H | Heal a teammate (Medic only) |
| X | End turn |

### Battlefield Symbols

| Symbol | Meaning |
|---|---|
| A | Assault |
| S | Sniper |
| M | Medic |
| E | Enemy |
| # | Obstacle |
| . | Available space |

### Soldier Statistics

| Soldier | Health | Damage | Attack Range | Ammunition |
|---|---:|---:|---:|---:|
| Assault | 100 | 25 | 2 | 10 |
| Sniper | 75 | 40 | 4 | 6 |
| Medic | 80 | 15 | 1 | 8 |

The Medic can restore up to 25 health points to an adjacent living teammate without exceeding the teammate's maximum health.

### Enemy Waves

| Wave | Number of Enemies | Enemy Health | Enemy Damage |
|---|---:|---:|---:|
| 1 | 2 | 40 | 7 |
| 2 | 3 | 50 | 9 |
| 3 | 4 | 60 | 11 |
| 4 | 5 | 70 | 13 |
| 5 | 6 | 80 | 15 |

## Project Structure

| File | Description |
|---|---|
| main.py | Main game loop, player input, and turn management |
| soldier.py | Soldier class, movement, combat, and healing |
| battlefield.py | Battlefield creation, position validation, and display |
| movement.py | Breadth-First Search pathfinding algorithm |
| enemy.py | Enemy class, targeting, movement, and combat |
| waves.py | Enemy spawning and wave difficulty |
| test_game.py | Automated tests for game functionality |
| README.md | Project documentation |

## Significant Algorithm: Breadth-First Search

The `find_best_move()` function implements Breadth-First Search to determine the next valid movement toward a target position.

The algorithm uses a list as a queue, a set to track visited positions, and a dictionary to record previous positions. It explores neighboring positions in four directions while avoiding obstacles and invalid locations.

Once a reachable destination is found, the algorithm reconstructs the path and returns the next position. If no valid path exists, the function returns `None`.

BFS was selected because all movements on the battlefield have equal cost, allowing it to find a shortest path to a reachable destination.

## Individual Contributions

The following attribution table identifies the primary author of each individual function and method in the project.

| File | Function or Method | Primary Author |
|---|---|---|
| battlefield.py | `Battlefield.__init__()` | Chukwuma Maduwuba |
| battlefield.py | `Battlefield.is_valid_position()` | Chukwuma Maduwuba |
| battlefield.py | `Battlefield.is_open()` | Chukwuma Maduwuba |
| battlefield.py | `Battlefield.movement_grid()` | Chukwuma Maduwuba |
| battlefield.py | `Battlefield.display()` | Chukwuma Maduwuba |
| enemy.py | `Enemy.__init__()` | Linfeng Jiang |
| enemy.py | `Enemy.is_alive()` | Linfeng Jiang |
| enemy.py | `Enemy.distance()` | Linfeng Jiang |
| enemy.py | `Enemy.select_target()` | Linfeng Jiang |
| enemy.py | `Enemy.attack()` | Linfeng Jiang |
| enemy.py | `Enemy.move()` | Linfeng Jiang |
| enemy.py | `Enemy.__str__()` | Linfeng Jiang |
| enemy.py | `enemy_turn()` | Linfeng Jiang |
| main.py | `select_unit()` | Chukwuma Maduwuba |
| main.py | `manual_movement()` | Chukwuma Maduwuba |
| main.py | `player_turn()` | Chukwuma Maduwuba |
| main.py | `display_status()` | Chukwuma Maduwuba |
| main.py | `replenish_ammo()` | Chukwuma Maduwuba |
| main.py | `main()` | Chukwuma Maduwuba |
| movement.py | `find_best_move()` | Chukwuma Maduwuba |
| soldier.py | `Soldier.__init__()` | Chukwuma Maduwuba |
| soldier.py | `Soldier.is_alive()` | Chukwuma Maduwuba |
| soldier.py | `Soldier.move()` | Chukwuma Maduwuba |
| soldier.py | `Soldier.attack()` | Chukwuma Maduwuba |
| soldier.py | `Soldier.heal()` | Chukwuma Maduwuba |
| soldier.py | `Soldier.__str__()` | Chukwuma Maduwuba |
| test_game.py | `test_movement()` | Chukwuma Maduwuba |
| test_game.py | `test_obstacle()` | Chukwuma Maduwuba |
| test_game.py | `test_boundary()` | Chukwuma Maduwuba |
| test_game.py | `test_occupied_position()` | Chukwuma Maduwuba |
| test_game.py | `test_attack()` | Chukwuma Maduwuba |
| test_game.py | `test_attack_range()` | Chukwuma Maduwuba |
| test_game.py | `test_healing()` | Chukwuma Maduwuba |
| test_game.py | `test_healing_limit()` | Chukwuma Maduwuba |
| test_game.py | `test_pathfinding()` | Chukwuma Maduwuba |
| test_game.py | `test_blocked_path()` | Chukwuma Maduwuba |
| waves.py | `spawn_wave()` | Linfeng Jiang |

## Programming Techniques 

The following table identifies the programming techniques each project member claims for individual credit. Each member claims two distinct techniques, with no overlapping claims.

| Programming Technique | Primary Author | Function or Method | Description |
|---|---|---|---|
| Comprehensions | Chukwuma Maduwuba | `Battlefield.movement_grid()` | Uses a list comprehension to copy battlefield rows and prevent unintended modifications to the original grid. |
| Sequence unpacking | Chukwuma Maduwuba | `find_best_move()` | Unpacks direction tuples into row and column offsets during breadth-first search. |
| Optional parameters | Linfeng Jiang | `Enemy.__init__()` | Uses a default attack range while allowing customized enemy attack ranges. |
| Magic methods other than `__init__()` | Linfeng Jiang | `Enemy.__str__()` | Provides a readable string representation of an enemy's name, health, and position. |

Additional programming concepts used throughout the project include object-oriented programming, dictionaries, sets, tuples, conditional statements, iteration, exception handling, automated testing, and modular programming.

## Testing

The project includes ten automated tests covering:

- Valid soldier movement
- Obstacle collision
- Battlefield boundaries
- Occupied positions
- Successful attacks
- Out-of-range attacks
- Healing
- Maximum health limits
- BFS pathfinding
- Unreachable destinations

Run the automated tests using:

```bash
python test_game.py
```

Manual gameplay testing was also performed to evaluate player movement, combat, enemy behavior, and the completion of the first wave.

## Sources and Acknowledgments

Last Stand incorporates gameplay concepts similar to those found in turn-based tactical strategy and wave-based survival games, such as:

- **XCOM 2:** Tactical combat, soldier roles, and attack ranges.
- **Into the Breach:** Grid-based movement, obstacles, and strategic decision-making.
- **Call of Duty: Zombies:** Surviving increasingly difficult waves of enemies.

Linfeng Jiang contributed to enemy behavior, enemy movement, wave generation, and the integration of the game's components.

Chukwuma Maduwuba contributed to pathfinding, soldier mechanics, battlefield management, player controls, and testing.

The project incorporates Python programming concepts and techniques covered throughout INST326.

## Conclusion

Last Stand gave us the opportunity to apply what we learned in INST326 to build a fun and interactive strategy game.