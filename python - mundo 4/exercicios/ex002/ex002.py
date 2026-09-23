class Gafanhoto:
    def __init__(self, nome="", idade=0, cor=""):
        self.nome = nome
        self.idade = idade
        self.cor = cor
        
    def aniversario(self):
        self.idade += 1
        
    def mensagem(self):
        return f'{self.nome} é Gafanhoto e tem {self.idade} anos de idade e tem a cor {self.cor}.'
    

g1 = Gafanhoto(nome="Lamia",idade=10, cor="Tricolor")
print(g1.mensagem())

g2 = Gafanhoto(nome="Luna", idade=9, cor="laranja")
print(g2.mensagem())

g3 = Gafanhoto(nome="Boru", idade=8, cor="branco")
print(g3.mensagem())