from ex008 import *

from rich import inspect, print


def main():
    c1 = ContaBancaria(111, "Jonathan", 5000)
    c1.depositar(-500)
    c1.sacar(-400)
    print(c1)
    inspect(c1, methods=True)


if __name__ == "__main__":
    main()