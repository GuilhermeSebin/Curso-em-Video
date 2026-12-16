def leiaInt(num):
    while True:
        try:
            n = int(input(msg))
        except (ValueError, TypeError):
            print("Digite um número inteiro válido")
            continue
        except KeyboardInterrupt:
            print("Entrada de dados interrompida pelo usuário.")
            return 0
        else:
            return n
        
        
        
def leiaFloat(num):
    while True:
        try:
            n = float(input(msg))
        except (ValueError, TypeError):
            print("Digite um número decimal válido")
            continue
        except KeyboardInterrupt:
            print("Entrada de dados interrompida pelo usuário.")
            return 0
        else:
            return n
        
    n1 = leiaInt("Valor inteiro: ")
    n2 = leiaFloat("Valor decimal: ")
    print(f"Valor digitado: {n1}")
    print(f'Valor decimal: {n2}')