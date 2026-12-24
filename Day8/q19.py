#Q19.Create a class Player with name.
#Create a class Team that contains multiple players.
#Add a method to display team members.

class player:
    def __init__(self, name):
        self.name = name

class Team:
    def __init__(self):
        self.players = []

    def add_player(self, player):
        self.player.append(player)

    def display(self):
        print("Team Members:")
        for player in self.players:
            print(player.name)

p1 = player("Virat")
p2 = player("Rohit")
p3 = player("Dhoni")

t = Team()

t.add_player(p1)
t.add_player(p2)
t.add_player(p3)

t.display()