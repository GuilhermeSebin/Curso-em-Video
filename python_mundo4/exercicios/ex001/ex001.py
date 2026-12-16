#objetos são variáveis evoluidas, que podem guardar dados e fazer ações com esses dados.

# declaração de classe: class MinhaCasa:
# atributos
# métodos
# declaração de objeto: obj = MinhaClasse()

class Gafanhoto:
    def __init__(self):
        self.nome = ""
        self.idade = 0
        
        
    def aniversario(self):
        self.idade += 1
        
        
    def mensagem(self):
        return f'{self.nome} é Gafanhoto e tem {self.idade} anos de idade.'
    

g1 = Gafanhoto()
g1.nome = "Stela"
g1.idade = 32
print(g1.mensagem())

g2 = Gafanhoto()
g2.nome = "Gui"
g2.idade = 37
print(g2.mensagem())
        
    