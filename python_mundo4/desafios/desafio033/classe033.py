from abc import ABC, abstractmethod
from datetime import date
class Pessoa(ABC):
    def __init__(self, nome:str, nasc:int):
        self._nome = nome
        self._nascimento = None
        self.nascimento = nasc
        
        
    @property
    def nascimento(self):
        return self._nascimento
    
    
    @nascimento.setter
    def nascimento(self, ano:int):
        if 1900 <= ano <= date.today().year:
            self._nascimento = ano
        else:
            raise ValueError("Ano {ano} inválido.")
    
    
    @property
    def idade(self):
        if self._nascimento is None:
            raise ValueError("Ano de nascimento não informado.")
        return date.today().year - self._nascimento
        
        
    @idade.setter
    def idade(self, valor):
        raise PermissionError("Não é possível alterar a idade. Mude o ano de nascimento.")
    

class Aluno(Pessoa):
    
    cursos_oficiais = ["ADM", "ADS", "ENG", "CONT"]
    
    def __init__(self, nome:str, nasc:int, curso):
        super().__init__(nome, nasc)
        self._curso = None
        self.curso = curso
        
        
    @property
    def curso(self):
        return self.curso
    
    
    @curso.setter
    def curso(self, curso):
        if curso in Aluno.cursos_oficiais:
            self._curso
        else:
            raise ValueError("O curso não está na lista oficial.")
    
    
    def add_curso(self, curso:str):
        curso = curso.strip().upper()
        
        if 3 <= len(curso) <= 5:
            Aluno.cursos_oficiais.append(curso)
        else:
            raise ValueError("Nome do curso está fora do padrão para inserção.")