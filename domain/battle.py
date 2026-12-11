from domain.character import Character
from domain.classes import Warrior, Mage, Rogue, Cleric

def run_special_round(attacker : Character, defender : Character) -> None:
    attacker.special_ability(defender)



def total_party_damage(players:list[Character], target:Character):
    for player in players:
        player.attack(target)
    print(f"Total party damage by {','.join(player.name for player in players)} done to {target.name}")