from rich import print, inspect
from rich.panel import Panel

class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco
        
    def __str__(self):
        return f"{self.nome} custa R$ {self.preco}."
    
    
    def etiqueta(self):
        conteudo = f"{self.nome.center(30, '-')} R$ {self.preco:.2f}"
        etiqueta = Panel(conteudo, title="Produto", width=50)
        print(etiqueta)
    
    
p1 = Produto("Poco X8 Pro", 3000.00)
p2 = Produto("Xbox Series S", 5000.00)

p1.etiqueta()
p2.etiqueta()
