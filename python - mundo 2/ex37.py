numero = int(input("Digite o número para conversão: "))

print('''Escolha a opção de conversão:
[1] - Binário
[2] - Octal
[3] - Hexadecimal''')

escolha = int(input("Digite a opção que deseja realizar: "))

if escolha == 1:
    print(f"{numero} convertido em binário é {bin(numero)[2:]}.")
elif escolha == 2:
    print(f"{numero} convertido em octal é {oct(numero)[2:]}.")
elif escolha == 3:
    print(f"{numero} convertido em hexadecimal é {hex(numero)[2:]}.")
else:
    print("Opção inválida. Tente novamente.")

