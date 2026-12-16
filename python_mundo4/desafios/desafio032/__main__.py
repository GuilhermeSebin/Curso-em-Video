from classe032 import *

def main():
    print("Criar conta")
    cc = ContaBancaria(111, "Josenildo", 10_000)
    print("Saque")
    cc.sacar(500)
    print("Alterar nome")
    cc.nome = "stela"



if __name__ == "__main__":
    main()