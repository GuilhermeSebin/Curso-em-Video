num = [[], []]
valor = 0
for c in range(0,8):
    valor = int(input(f"Digite o {c}º valor: "))
    if valor % 2 == 0:
        num[0].append(valor)
    else:
        num[1].append(valor)

num[0].sort()
num[1].sort()

print(f'Valores pares: {num[0]}')
print(f'Valores ímpares: {num[1]}')