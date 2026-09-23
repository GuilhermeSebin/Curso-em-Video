import moeda

preco = float(input("Digite o preço: R$ "))
taxa = float(input("Qual a taxa de juros ou desconto em porcentagem: "))
print(f'A metade de {moeda.moeda(preco)} é R$ {moeda.metade(preco, True)}')
print(f'O dobro de {moeda.moeda(preco)} é R$ {moeda.dobro(preco, True)}')
print(f'O valor com aumento de {taxa:.2f}% é R$ {moeda.aumentar(preco, taxa, True)}')
print(f'O valor com desconto de {taxa:.2f}% é R$ {moeda.diminuir(preco, taxa, True)}')