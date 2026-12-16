from rich import print
from rich.panel import Panel

class Caneta:
    def __init__(self, cor = "azul"):
        match cor.lower().strip():
            case "azul":
                escolha = "[blue]"
            case "vermelha" | "vermelho":
                escolha = "[red]"
            case "verde":
                escolha = "[green]"
            case _:
                escolha = "[white]"
        self.cor = escolha
        self.tampada = True
        
    def escrever(self, msg):
        if self.tampada:
            print(f":prohibited: {self.cor}caneta[/] está tampada")
        print(f"{self.cor}{msg}[/]")

    
    def quebrar_linha(self, qtd = 1):
        print("\n" * qtd, end='')
    
    def tampar(self):
        self.tampada = True
    
    def destampar(self):
        self.tampada = False
        

c1 = Caneta("azul")
c2 = Caneta("vermelha")
c3 = Caneta("verde")
c1.destampar()
c2.destampar()
c3.destampar()

c1.escrever("Motherfucker")
c1.quebrar_linha(1)
c2.escrever("Motherfucker")
c2.quebrar_linha(2)
c3.escrever("Motherfucker")
