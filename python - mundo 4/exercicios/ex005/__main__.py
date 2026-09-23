from rich import print, inspect
from classes005 import Aluno, Professor, Funcionario

a1 = Aluno(nome="Guilherme", idade=37, curso="BigData", turma=4)
a1.fazer_aniversario()
print(a1.nome, a1.curso, a1.turma)
a1.fazer_matricula()


p1 = Professor(nome="Jorge", idade=55, especialidade="Redes", nivel="PhD")
p1.fazer_aniversario()
print(p1.nome, p1.especialidade)
p1.dar_aula()


f1 = Funcionario(nome="Talita", idade=29, cargo="Supervisor", setor="Administração")
print(f1.nome)
f1.bater_ponto()
