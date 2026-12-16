from rich import print
from rich import inspect

class Funcionario:
    def __init__(self, nome, setor, cargo):
        self.nome = nome
        self.setor = setor
        self.cargo = cargo
        
    
    def apresentar(self):
        return f"Olá, meu nome é {self.nome}, sou {self.setor} de nível {self.cargo}."
    
    

f1 = Funcionario("Stela", "QA", "Senior")
f2 = Funcionario("Guilherme", "Estudante", "Noob")

print(f1.apresentar())
print(f2.apresentar())