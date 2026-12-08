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
        self.mana = 50


    def special_ability(self, target:Character) -> None:
        cost = 20
        if self.mana < cost :
            print("Not enough mana to cast Fireball")
            return
        self.mana -= cost
        damage = int(self.attack_power * 3)
        target.take_damage(damage)
        print(f"{self.name} casts Fireball on {target.name} for {damage} damage")




class Rogue(Character):
    def __init__(self, name):
        super().__init__(name, health = 90, attack_power = 14)

    
    def special_ability(self, target : Character) -> None:
        crit = int(self.attack_power * 2)
        target.take_damage(crit)
        print(f"{self.name} uses Backstab {crit} damage to {target.name}")




class Cleric(Character):
    def __init__(self, name):
        super().__init__(name, health = 150, attack_power = 0)
        self.healing_power = 60


    def special_ability(self, target : Character) -> None:
        cost = 15
        if target.is_alive == True :
            if self.healing_power < cost :
                print("Not enough Healing power!")
                return
            self.healing_power -= cost
            target.heal(30)
            print(f"{self.name} Healed {target.name} with 30 Healing power!!")
            return
        print(f"{target.name} is DEAD!!. {self.name} cannot revive {target.name}")

    