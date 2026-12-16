from rich import print, inspect
from classes import Aluno, Professor, Funcionario, Pessoa

def main(): 
    a1 = Aluno("Guilherme", 37, "Big Data", "Turma 01")
    #a1.fazer_aniversario()
    a1.fazer_matricula()
    a1.estudar()
    #inspect(a1, methods=True)

    p1 = Professor("Fernanda", 37, "Matemática", "Mestrado")
    #p1.fazer_aniversario()
    p1.dar_aula()
    p1.estudar()
    #inspect(p1, methods=True)


    f1 = Funcionario("Fernanda", 40, "Assistente", "Graduação")
    f1.bater_pronto()
    f1.estudar()
    #inspect(f1, methods=True)


if __name__ == "__main__":
    main()