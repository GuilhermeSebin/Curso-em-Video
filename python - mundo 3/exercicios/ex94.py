pessoa = dict()
galera = list()
soma = media = 0
while True:
    pessoa.clear()
    pessoa['nome'] = str(input('Nome: '))
    while True:
        pessoa['sexo'] = str(input('Sexo [M/F]: ')).upper()[0]
        if pessoa['sexo'] in 'MF':
            break
        else:
            print("Erro! Digite apenas M ou F")

    pessoa['idade'] = int(input("Idade: "))
    soma += pessoa['idade']
    galera.append(pessoa.copy())
    while True:
        resp = str(input("Quer continuar? [S/N]: ")).upper()[0]
        if resp in 'SN':
            break
        print("Erro. Responda apenas S ou N.")
    if resp == 'N':
        break
print('-' * 30)
print(f'Temos {len(galera)} pessoas cadastradas.')
print('-' * 30)
media = soma /len(galera)
print(f'A média das idades é {media:5.2f}')
print('-' * 30)
print(f'As pessoas cadastradas com o sexo Feminino são: ', end='')
for f in galera:
    if f['sexo'] in 'Ff':
        print(f"{f['nome']}", end='')

print('-' * 30)
print('Lista de pessoas com idade acima da média:')
for a in galera:
    if a['idade'] >= media:
        print('      ', end='')
        for k, v in a.items():
            print(f'{k} = {v}; ', end='')
        print()