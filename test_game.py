
from soldier import Soldier
from battlefield import Battlefield


battlefield = Battlefield()

soldiers = [
    Soldier("Assault", "Assault", (7, 2)),
    Soldier("Sniper", "Sniper", (7, 3)),
    Soldier("Medic", "Medic", (7, 4))
]

enemies = []

# Display the original battlefield.
battlefield.display(soldiers, enemies)

# Display soldier information.
for soldier in soldiers:
    print(soldier)

# Test soldier movement.
assault = soldiers[0]

grid = battlefield.movement_grid(
    soldiers, enemies, assault
)

assault.move((4, 2), grid)

print("\nAfter moving Assault:")

battlefield.display(soldiers, enemies)

print(assault)

# Test the medic's healing ability.
sniper = soldiers[1]
medic = soldiers[2]

sniper.health -= 30

print("\nTesting healing:")
print(medic.heal(sniper))
print(sniper)
