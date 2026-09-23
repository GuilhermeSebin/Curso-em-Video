num = (int(input("Digite um numero: ")), int(input("Digite outro numero: ")), int(input("Digite mais um numero: ")), int(input("Digite o último numero: ")))
print(f'Você digitou {num}')

print(f"O valor 9 apareceu {num.count(9)} vezes")
if 3 in num:
    print(f'O valor 3 apareceu na posição {num.index(3)+1}ª posição')
else:
    print("O valor 3 não foi inserido.")
print("Os valores pares foram: ")
for n in num:
    if n % 2 == 0:
        print(n, end= ' ')
    else:
        print("Não foram digitados números pares.")