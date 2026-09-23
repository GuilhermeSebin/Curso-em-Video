import moeda

preco = float(input("Digite o preço: R$ "))
taxa = float(input("Qual a taxa de juros ou desconto em porcentagem: "))
print(f'A metade de {moeda.moeda(preco)} é R$ {moeda.moeda(moeda.metade(preco))}')
print(f'O dobro de {moeda.moeda(preco)} é R$ {moeda.moeda(moeda.dobro(preco))}')
print(f'O valor com aumento de {taxa:.2f}% é R$ {moeda.moeda(moeda.aumentar(preco, taxa))}')
print(f'O valor com desconto de {taxa:.2f}% é R$ {moeda.moeda(moeda.diminuir(preco, taxa))}')