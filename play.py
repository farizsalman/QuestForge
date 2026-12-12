from domain.character import Character
from domain.classes import Warrior, Mage, Cleric, Rogue
from domain.battle import run_special_round, total_party_damage

if __name__ =="__main__":
    # hero = Character("Aria", 100, 15)
    # goblin = Character("Goblin", 30, 5)
    # knight = Character("Knight", 70, 10)
    # orc = Character("Orc", 40, 10)


    # print(hero.describe())
    # print(goblin.describe())
    # print(knight.describe())
    # print(orc.describe())


    # hero.attack(goblin)
    # print(goblin.describe())


    # # 3 way attack
    # # attack 1
    # knight.attack(orc)
    # print(orc.describe())
    # orc.attack(knight)
    # print(knight.describe())

    # # attack 2
    # knight.attack(orc)
    # print(orc.describe())
    # orc.attack(knight)
    # print(knight.describe())

    # # attack 3
    # knight.attack(orc)
    # print(orc.describe())
    # orc.attack(knight)
    # print(knight.describe())

    # # test heal
    # orc.heal(20)
    # print(orc.describe())
    # knight.heal(90)
    # print(knight.describe())


    # # level 2 test
    # hero = Character("Aria",100,15)
    # hero.take_damage(150)
    # print(hero.health)

    # hero.heal(-10)
    # print(goblin.describe())
    # goblin.heal(50)
    # print(goblin.describe())


    # # level 3 test
    # print("hello")
    # warrior = Warrior("Bram")
    # mage = Mage("Sylla")
    # rogue = Rogue("Dobi")
    # cleric = Cleric("Healer")

    # warrior.special_ability(mage)
    # print(mage.describe())
    # mage.special_ability(rogue)
    # rogue.special_ability(cleric)
    # warrior.special_ability(mage)
    # warrior.special_ability(mage)
    # print(mage.describe())
    # cleric.special_ability(mage)
    # cleric.special_ability(warrior)
    # print(cleric.describe())


    # Level 4 test
    party = [Warrior("Bram"), Mage("Sylla"), Rogue("Dobi"), Cleric("Healer")]
    dummy = Warrior("Training dummy")

    for member in party:
        run_special_round(member,dummy)
        print(f"Dummy HP {dummy.health}")

    print("Hello")
    total_party_damage(party,dummy)

    # Level 5 test
    #test = Character("test",10,1)