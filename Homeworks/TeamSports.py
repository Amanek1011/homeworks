class Player:
    def _init_(self, name, position, number):
        self.name = name
        self.position = position
        self.number = number

    def play(self):
        print(f"Игрок {self.name} играет на позиции {self.position} с номером {self.number}")


class Attack(Player):
    def __init__(self, name, number):
        super()._init_(name, "нападающий", number)

    def attack_goal(self):
        print(f"Нападающий {self.name} забил гол!")

class Goalkeaper(Player):
    def __init__(self, name, number):
        super()._init_(name, "вратарь", number)

    def goalkeaper(self):
        print(f"Вратарь {self.name} отбил удар!")



player_1 =Attack("Иван", 9)
player_1.play()
player_1.attack_goal()

player_2 = Goalkeaper("Сергей", 1)
player_2.play()
player_2.goalkeaper()