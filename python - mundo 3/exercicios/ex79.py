numeros = list()
while True:
    num = int(input("Digite um número: "))
    if num not in numeros:
        numeros.append(num)
        print("Valor adicionado com sucesso!")
    else:
        print("Valor duplicado. Não adicionado à lista.")
        

    resposta = str(input("Quer continuar? [S/N]: "))
    if resposta in 'Nn':
        break
numeros.sort()
print(f"Você digitou os números: {numeros}.")