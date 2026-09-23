print("Digite dois valores para saber qual é o maior.")
n1 = float(input("Primeiro número: "))
n2 = float(input("Segundo número: "))

if n1 > n2:
    print(f"{n1} é maior que {n2}.")
elif n1 < n2:
    print(f"{n2} é maior que {n1}.")
else:
    print("Os números são iguais.")