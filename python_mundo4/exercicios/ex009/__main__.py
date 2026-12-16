from rich import inspect, print
from ex009 import *


def main():
    av1 = Avaliacao("Pedro", "Biologia", 7.4)
    av1.set_nota(9)
    print(f"{av1.nome} tirou {av1.get_nota()}")
    inspect(av1, methods=True)


if __name__ == "__main__":
    main()