soma_idade = 0
maior_idade_homem = 0
nome_velho = ''
total_mulher_20 = 0
for p in range(1, 5):
    print(f"-----{p}ª pessoa -----")
    nome = str(input("Nome: ")).strip()
    idade = int(input("Idade: "))
    sexo = str(input("Sexo (M) ou (F): ")).strip()
    soma_idade += idade
    if p == 1 and sexo in 'Mm':
        maior_idade_homem = idade
        nome_velho = nome
    if sexo in "Mm" and idade > maior_idade_homem:
        maior_idade_homem = idade
        nome_velho = nome
    if sexo in "Ff" and idade < 20:
        total_mulher_20 += 1



media_idade = soma_idade/p
print(f"A média das idades é {media_idade}.")
print(f"O nome do mais velho é {nome_velho}.")
print(f"A idade da pessoa mais velha é {idade}.")
print(f" Ao todo são {total_mulher_20} mulheres com menos de 20 anos.")




