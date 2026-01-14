import random

class Player:
    def __init__(self ,name ,health ,attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power

    def punch(self, victum):
        victum.health=victum.health-self.attack_power
        print(f"{self.name}thows a punch enemy")
        print(victum.health)

    def heal(self):
        self.health+=self.attack_power
        print(f"{self.name} heal from enemy attack by {self.health}")
    
class wizard(Player):
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        

    def fireball(self, victum):
        victum.health = victum.health - self.attack_power

def main():
    hero = Player(input("hero name : "),100,5)
    vex = Player(wizard(input("pet vex name : "),70,50))
    goblin = Player(input("goblin name : "),100,5)
    while(hero.health>0 and goblin.health>0):
        turn = random.choice(["hero","goblin","vex"])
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
        if turn == "vex":
            turn = random.choice(["hero","goblin"])
            if turn == "hero":
                vex.fireball(hero)
            elif turn == "goblin":
                vex.fireball(goblin)
    print("winnner is: ")
    if hero.health > 0:
        print(f"Hero {hero.name} wins!")
    else:
        print(f"Goblin {goblin.name} wins!")

if __name__ == "__main__":
    main()