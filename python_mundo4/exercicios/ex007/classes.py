from abc import ABC, abstractmethod



class Pessoa(ABC):
    def __init__(self, nome='', idade=0):
        self.nome = nome
        self.idade = idade
        
    
    def fazer_aniversario(self):
        self.idade += 1
        
    @abstractmethod
    def estudar(self):
        pass
        
    
    
class Aluno(Pessoa):
    def __init__(self, nome, idade, curso, turma):
        super().__init__(nome, idade)
        self.curso = curso
        self.turma = turma
    
    def estudar(self):
        print(f"O aluno {self.nome} está estudando {self.curso} na turma {self.turma}.")
        
    def fazer_matricula(self):
        print(f"O aluno {self.nome} realizou a matrícula.")





class Professor(Pessoa):
    def __init__(self, nome, idade, especialidade, nivel):
        super().__init__(nome, idade)
        self.especialidade = especialidade
        self.nivel = nivel

    def estudar(self):
        print(f"O professor {self.nome} é {self.especialidade} de nível {self.nivel}.")
    
    def dar_aula(self):
        print(f"O professor {self.nome} começou a dar aula.")
    
    
    
    

class Funcionario(Pessoa):
    def __init__(self, nome, idade, cargo, setor):
        super().__init__(nome, idade)
        self.cargo = cargo
        self.setor = setor
    
    def estudar(self):
        print(f"O funcionário {self.nome} se especializa para área de {self.setor}.")
    
    def bater_pronto(self):
        print(f"O(A) funcionário(a) {self.nome} bateu o ponto.")