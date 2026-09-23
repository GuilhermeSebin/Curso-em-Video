times = ('Corinthians', 'Palmeiras', 'Santos', 'Grêmio', 'Cruzeiro',
        'Flamengo', 'Vasco', 'Chapecoense', 'Atlético-MG', 'Botafogo',
        'Atlético-PR', 'Bahia','São Paulo', 'Fluminense', 'Sport',
        'Vitória', 'Coritiba', 'Avaí', 'Ponte Preta', 'Atlético-GO')
print("-="*30)
print(f"Lista dos 5 primeiros colocados no Brazileirão: {times[:5]}")
print("-="*30)
print(f"Lista dos 4 últimos colocados no Brazileirão: {times[-4:]}")
print("-="*30)
print(f"Times em ordem alfabética: {sorted(times)}")
print("-="*30)
print(f'Chapecoense está ná {times.index("Chapecoense")+1}ª posição.')
print("-="*30)