from datetime import date
total_maior = 0
total_menor = 0
atual = date.today().year
for pessoas in range(1,8):
    nasc = int(input(f"Em que ano a {pessoas}ª pessoa nasceu? "))
    idade = atual - nasc

    if idade >= 21:
        total_maior += 1
    else:
        total_menor += 1

print(f"Pessoas maiores de idade: {total_maior}")
print(f"Pessoas menores de idade: {total_menor}")