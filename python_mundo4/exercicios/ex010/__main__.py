from rich import inspect, print
from .ex010 import *


def main():
    av1 = Avaliacao("Pedro", "Biologia", 7.4)
    av1.nota = 9.8
    print(f"{av1.nome} tirou {av1.nota} em {av1.disciplina}")
    inspect(av1, methods=True)


if __name__ == "__main__":
    main()