resp = 'S'
soma = cont = media = maior = menor = 0

while resp in 'Ss':
    num = int(input("Digite um número: "))
    cont += 1
    soma += num
    if cont == 1:
        maior = menor = num
    else:
        if num > maior:
            maior = num
        if num < menor:
            menor = num

    resp = str(input("Quer continuar? ")).strip().upper()

media = soma/cont


print(f'Você digitou {cont} números e a média é {media}.')
print(f"O maior valor é {maior} e o menor valor é {menor}.")
print("Finalizado")