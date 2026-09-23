tot18 = 0
tothomens = 0
totM20 = 0
while True:
    idade = int(input("Qual sua idade? "))
    sexo = ' '
    while sexo not in 'MF':
        sexo = str(input("Qual seu sexo? [M/F] ")).strip().upper()[0]

    if idade >= 18:
        tot18 += 1
    if sexo == 'M':
        tothomens += 1
    if sexo == 'F' and idade < 20:
        totM20 += 1

    resposta = ' '
    while resposta not in 'SN':
        resposta = str(input("Quer continuar? [S/N] ")).strip().upper()[0]
    if resposta == 'N':
        break

print(f'Total de pessoas com mais de 18 anos: {tot18}.')
print(f"Total de homens cadastrados: {tothomens}.")
print(f"{totM20} mulheres com menos de 20.")