from rich import print, inspect
from classesex005 import Aluno, Professor, Funcionario

class Pessoa:
    def __init__(self, nome='', idade=0):
        self.nome = nome
        self.idade = idade
        
    
    def fazer_aniversario(self):
        self.idade += 1
        
    
    
class Aluno(Pessoa):
    def __init__(self, nome, idade, curso, turma):
        super().__init__(nome, idade)
        self.curso = curso
        self.turma = turma
        
        
    def fazer_matricula(self):
        print(f"O aluno {self.nome} realizou a matrícula.")





class Professor(Pessoa):
    def __init__(self, nome, idade, especialidade, nivel):
        super().__init__(nome, idade)
        self.especialidade = especialidade
        self.nivel = nivel

    def dar_aula(self):
        print(f"O professor {self.nome} começou a dar aula.")
    
    
    
    

class Funcionario(Pessoa):
    def __init__(self, nome, idade, cargo, setor):
        super().__init__(nome, idade)
        self.cargo = cargo
        self.setor = setor
        
    
    def bater_pronto(self):
        print(f"O(A) funcionário(a) {self.nome} bateu o ponto.")
        
        
        
        

    
    
a1 = Aluno("Guilherme", 37, "Big Data", "Turma 01")
#a1.fazer_aniversario()
a1.fazer_matricula()
inspect(a1, methods=True)

p1 = Professor("Fernanda", 37, "Matemática", "Mestrado")
#p1.fazer_aniversario()
p1.dar_aula()
inspect(p1, methods=True)


f1 = Funcionario("Fernanda", 40, "Assistente", "Graduação")
f1.bater_pronto()
inspect(f1, methods=True)