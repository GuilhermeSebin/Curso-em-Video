num1 = int(input("Primeiro número: "))
num2 = int(input("Segundo número: "))
opcao = 0
produto = 0
while opcao != 5:
    print("=-" * 10)
    print('''
    [1] soma
    [2] multiplicar
    [3] maior
    [4] novos números
    [5] sair do programa''')
    opcao = int(input("Qual sua opção? "))

    if opcao == 1:
        soma = num1 + num2
        print(f"A soma entre {num1} e {num2} é {soma}.")
    elif opcao == 2:
        produto = num1*num2
        print(f"A multiplicação entre {num1} e {num2} é {produto}.")
    elif opcao == 3:
        if num1 > num2:
            maior = num1
        else:
            maior = num2
        print(f"O maior valor entre {num1} e {num2} é {maior}.")
    elif opcao == 4:
        print("informe os novos números: ")
        num1 = int(input("Primeiro número: "))
        num2 = int(input("Segundo número: "))
    elif opcao == 5:
        print("Fim.")
        break
    else:
        print("Opção inválida. Tente novamente.")
