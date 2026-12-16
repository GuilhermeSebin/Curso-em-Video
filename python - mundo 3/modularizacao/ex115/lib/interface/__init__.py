def linha(tam=42):
    return '-' * tam


def cabecalho(txt):
    print(linha())
    print(txt)
    print(linha())
    

def leiaInt(msg):
    while True:
        try:
            n = int(input(msg))
        except(ValueError, TypeError):
            print("\033[31mErro! Digite um número inteiro válido.\033[m]")
            continue
        except(KeyboardInterrupt):
            print("Entrada de dados interrompida pelo usuário.")
            return 0
        else:
            return n
        

def leiaFloat(msg):
    while True:
        try:
            n = float(input(msg))
        except(ValueError,TypeError):
            print("Erro! Digite um número real válido.")
            continue
        except(KeyboardInterrupt):
            print("Programa interrompido pelo usuário.")
            return 0
        else:
            return n
        
        
def menu(lista):
    cabecalho("MENU PRINCIPAL")
    c = 1
    for item in lista:
        print(f"{c} - {item}")
        c += 1
    print(linha())
    opc = leiaInt("Sua opção: ")
    return opc