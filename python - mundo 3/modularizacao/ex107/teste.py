import moeda

preco = float(input("Digite o preço: R$ "))
taxa = float(input("Qual a taxa de juros ou desconto em porcentagem: "))
print(f'A metade do preço é R$ {moeda.metade(preco)}')
print(f'O dobro do preço é R$ {moeda.dobro(preco)}')
print(f'O valor com aumento da taxa de {taxa:.2f}% é R$ {moeda.aumentar(preco, taxa)}')
print(f'O valor com desconto de {taxa:.2f}% é R$ {moeda.diminuir(preco, taxa)}')