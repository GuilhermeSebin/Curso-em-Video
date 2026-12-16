from funcionarios import *
from rich import print, inspect


def main():
    f1 = FuncionarioHorista("Guilherme", 15)
    f1.calcular_salario()
    f1.analisar_salario()
    #inspect(f1)
    
    f2 = FuncionarioMensalista("Stela", 7700)
    f2.calcular_salario()
    f2.analisar_salario()
    



if __name__ == "__main__":
    main()