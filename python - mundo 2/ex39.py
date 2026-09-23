from datetime import date

atual = date.today().year
nascimento = int(input("Ano de nascimento: "))
idade = atual - nascimento

print(f"Quem nasceu em {nascimento}, tem {idade} em {atual}")

if idade == 18:
    print("Você tem que se alistar imediatamente.")
elif idade < 18:
    saldo = 18 - idade
    print(f"Você deverá se alistar em {saldo}")
elif idade > 18:
    saldo = idade - 18
    print(f"Você já deveria ter se alistado há {saldo} anos.")
