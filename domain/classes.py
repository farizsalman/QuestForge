from domain.character import Character

class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, health = 120, attack_power = 18)


    def special_ability(self, target:Character) -> None:
        bonus = int(self.attack_power * 1.5)
        target.take_damage(bonus)
        print(f"{self.name} uses Cleave! {bonus} damage to {target.name}")



class Mage(Character):
    def __init__(self, name):
        super().__init__(name, health = 80, attack_power = 10)




class Rogue(Character):
    def __init__(self, name):
        super().__init__(name, health = 90, attack_power = 14)




class Cleric(Character):
    def __init__(self, name):
        super().__init__(name, health = 150, attack_power = 0)