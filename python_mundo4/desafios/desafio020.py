from rich import print
from rich.panel import Panel
from rich import inspect


class Gamer:
    def __init__(self, nome, nick):
        self.nome = nome
        self.nick = nick
        self.favoritos = list()
        
        
    def add_favoritos(self, game):
        self.favoritos.append(game)
        self.favoritos= sorted(self.favoritos, key=str.lower)
    
    def ficha(self):
        conteudo = f"Nome real: {self.nome}"
        conteudo += f"\nJogos favoritos: "
        for game in enumerate(self.favoritos):
            conteudo += f"\n:video_game: [blue]{game}[/]"
        painel = Panel(conteudo, title=f"Jogador {self.nick}", width=40)
        print(painel)
        
        

j1 = Gamer("Guilherme", "Jeipo")
j1.add_favoritos("Super Mario World")
j1.add_favoritos("Final Fantasy VII")
j1.add_favoritos("Metal Gear Solid 5")
j1.ficha()

j2 = Gamer("Stela", "Lady Stelariz")
j2.add_favoritos("League of Legends")
j2.add_favoritos("Grounded")
j2.ficha()