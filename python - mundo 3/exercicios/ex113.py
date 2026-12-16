# Reescreva a função leiaint() do desafio 104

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

num = leiaInt("Digite um valor: ")
num1 = leiaFloat("Digite um valor real: ")
print(f"Os valores digitados foram {num} e {num1}.")

