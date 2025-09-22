class Hero:
    def __init__(self, name, health, damage, protection):
        self.name = name
        self.health = health
        self.damage  = damage
        self.protection = protection

    def initialization_with_initial_parameters(self):
        print('Name of Hero',self.name)
        print('Health of Hero', self.health)
        print('Damage inflicted by the Hero', self.damage)
        print('Hero protection', self.protection)

    def increase_defense(self):
        new_protection = int(self.protection * 1.5)
        if new_protection > 100:
            self.defense = 100
        else:
            self.defense = new_protection

    def deal_damage(self):
        return self.damage

    def receive_damage(self, damage):
        blocked_damage = damage*(self.protection/100)
        true_damage = damage - blocked_damage
        self.health -= true_damage
        print(self.name, 'получил', true_damage,'урона', 'заблокировано урона', blocked_damage, 'осталось', self.health, 'hp')


hero = Hero("Олег", 60, 20, 20)
hero.initialization_with_initial_parameters()
hero.increase_defense()
hero.deal_damage()
hero.receive_damage(20)
