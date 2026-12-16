from classe033 import *


def main():
    a = Aluno("Marcia", 2001, "ADS")
    a.add_curso("moda")
    print(a.cursos_oficiais)
    print(a.__dict__)



if __name__ == "__main__":
    main()