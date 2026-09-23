from datetime import date

nascimento = int(input("Data de nascimento: "))
atual = date.today().year
idade = atual - nascimento

print(f"O atleta tem {idade} anos.")

if idade <= 9:
    print("Categoria Mirim.")
elif idade <= 14:
    print("Categoria Infantil.")
elif idade <= 19:
    print("Categoria Júnior.")
elif idade <= 25:
    print("Categoria Sênior.")
else:
    print("Categoria Master.")
