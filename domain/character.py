from abc import ABC, abstractmethod
class Character(ABC):
    def __init__(self, name:str, health:int, attack_power:int):
        self.name = name
        self._health = health
        self.__max_health = health
        self.attack_power = attack_power


    def describe(self):
        return f"{self.name} has {self.health} HP and {self.attack_power} ATK"


    @property
    def health(self) ->int:
        return self._health

    @property
    def is_alive(self) ->bool:
        return self._health >0

    def take_damage(self,amount:int) -> None:
        if amount < 0:
            raise ValueError("Damage cannot be Negative")
        self._health = max(0, self._health - amount)

    def heal(self, amount: int)-> None:
        if amount < 0 :
            print("Heal cannot be negative")
            return
        self._health = min(self.__max_health, self._health +  amount)

    def attack(self, target : "Character") -> None:
        if not self.is_alive:
            return
        target.take_damage(self.attack_power)
        print(f"{self.name} attacks {target.name} for {self.attack_power} damage!")

    @abstractmethod
    def special_ability(self, target: "Character") ->None:
        raise NotImplementedError
    





