import rich
from classe030 import Credencial

def main():
    c = Credencial()
    c.senha = str(input("Digite sua senha: "))
    print(c.senha)
    
    c.validar('CeV!@')








if __name__ == "__main__":
    main()