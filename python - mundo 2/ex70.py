total = totmil = menor = cont = 0
barato = ' '
while True:
    nome = str(input("Nome do produto: ")).capitalize()
    preco = float(input("Preço do produto: R$ "))
    total += preco
    cont += 1
    if preco > 1000:
        totmil += 1

    if cont == 1:
        menor = preco
        barato = nome
    else:
        if preco < menor:
            menor = preco
            barato = nome

    resposta = ' '
    while resposta not in "SN":
        resposta = str(input("Quer continuar? [S/N]: ")).strip().upper()
    if resposta == 'N':
        break


print(f"Total da compra: R$ {total:.2f}")
print(f"Quantidade de produtos que custam mais de R$ 1000,00: {totmil}.")
print(f"O produto {barato} foi o mais barato, custando R$ {menor}")