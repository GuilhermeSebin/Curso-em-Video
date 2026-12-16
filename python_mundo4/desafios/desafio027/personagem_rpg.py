from abc import ABC, abstractmethod
from rich import print
import random

class Personagem(ABC):
    def __init__(self, nome, vida):
        self.nome = nome
        self.vida = vida
        self.golpes = []
        
        
    def atacar(self, alvo, forca = 30):
        if self.vida > 0 and alvo.vida > 0:
            golpe = self.golpes[random.randrange(0, len(self.golpes))]
            print(f"[green]{self.nome}[/] ({self.vida} PV) ataca [yellow]{alvo.nome}[/] ({alvo.vida} PV) com [magenta]{golpe}[/] de força {forca}!")
            alvo.receber_dano(forca)
        else:
            print(f"{self.nome} não pode atacar {alvo.nome}.")
    

    def receber_dano(self, dano):
        fator = random.randint(0, dano)
        self.vida = self.vida - fator
        if self.vida < 0:
            self.vida = 0
        print(f"[blue]{self.nome}[/] recebeu [red]{fator} de dano![/]")
    
    
    @abstractmethod
    def curar(self):
        pass



class Guerreiro(Personagem):
    def __init__(self, nome, vida):
        super().__init__(nome, vida)
        self.golpes = ["Ollie", "Kick Flip", "900 Aerial"]
        

    def curar(self):
        fator = random.randint(0, 50)
        self.vida += fator
        print(f"{self.nome} usou bandagem e recuperou [green]{fator}[/] PV")



class Mago(Personagem):
    def __init__(self, nome, vida):
        super().__init__(nome, vida)
        self.golpes = ["Controle Remoto", "Levitação", "Explosão de Salsicha"]


    def curar(self):
        fator = random.randint(0, 100)
        self.vida += fator
        print(f"{self.nome} usou cura e recuperou [green]{fator}[/] PV")