import random

class Player:
    def __init__(self ,name ,health ,attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power

    def punch(self, victum):
        victum.health=victum.health-self.attack_power
        print(f"{self.name} thows a punch enemy")
        print(victum.health)

    def heal(self):
        self.health+=self.attack_power
        print(f"{self.name} heal from enemy attack by {self.health}")
    
class wizard(Player):
    def __init__(self, name, health, attack_power):
        super().__init__(name, health, attack_power)

    def fireball(self, victum):
        victum.health = victum.health - self.attack_power

class Knight(Player):
    def __init__(self, name, health, attack_power):
        super().__init__(name, health, attack_power)

    def Sword_Swing(self, victum):
        victum.health -= self.attack_power
        


def main():
    hero = Player(input("hero name : "),100,5)
    vex = wizard(input("pet vex name : "),70,50)
    goblin = Player(input("goblin name : "),100,5)
    doger = Knight(input("goblin dog name : "),100, 1)
    while(hero.health>0 and goblin.health>0):
        turn = random.choice(["hero","goblin","vex","doger"])
        action = random.choice(["punch","heal"])
        if turn == "hero":
            if action == "punch":
                hero.punch(goblin)
            elif action == "heal":
                hero.heal()
        elif turn == "goblin":
            if action == "punch":
                goblin.punch(hero)
            elif action == "heal":
                goblin.heal()
        elif turn == "vex":
            turn = random.choice(["hero","goblin"])
            if turn == "hero":
                print("vex is a dog")
                vex.fireball(hero)
            elif turn == "goblin":
                print("vex is a god")
                vex.fireball(goblin)
        elif turn == "doger":
            turn = random.choice(["hero","goblin"])
            if turn == "hero":
                print("dog is a dog hit hero")
                doger.Sword_Swing(hero)
            elif turn == "goblin":
                print("dog is a god hit gobgob")
                doger.Sword_Swing(goblin)
        print(f"Hero : {hero.health} vs Goblin : {goblin.health}")
    print("winnner is: ")
    if hero.health > 0:
        print(f"Hero {hero.name} wins!")
    else:
        print(f"Goblin {goblin.name} wins!")

if __name__ == "__main__":
    main()