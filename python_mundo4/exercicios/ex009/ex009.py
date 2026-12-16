from abc import ABC


class Avaliacao(ABC):
    def __init__(self, nome, disciplina, nota=0):
        self.nome = nome
        self.disciplina = disciplina
        self._nota = nota
        
        
    def get_nota(self): #método getter
        return self._nota
    
    
    def set_nota(self, valor): #método setter
        if 0 <= valor <= 10:
            self._nota = valor
        else:
            print("Nota inválida.")