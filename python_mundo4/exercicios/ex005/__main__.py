from rich import print, inspect
from classesex005 import Aluno, Professor, Funcionario
    
    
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