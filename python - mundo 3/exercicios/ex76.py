# Lista de preços com tuplas


listagem = ('Lápis', 1.75,
            'borracha', 2.00,
            'caderno', 5.50,
            'régua', 3.00)
print("Lista de Preços")
print('='*50)

for pos in range(0, len(listagem)):
    if pos % 2 == 0:
        print(f'{listagem[pos]:.<30}', end='')
    else:
        print(f'R$ {listagem[pos]:5.2f}')
print('='*50)