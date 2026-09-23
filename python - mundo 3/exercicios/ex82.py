num = list()
par = []
impar = []

while True:
    num.append(int(input("Digite um número: ")))
    resp = str(input("Quer continuar? [S/N]: "))
    if resp in 'Nn':
        break

for i, v in enumerate(num):
    if v % 2 == 0:
        par.append(v)
    elif v % 2 == 1:
        impar.append(v)


print(f'A lista original é {num}')
print(f'A lista com números pares é {par}')
print(f"A lista com números ímpares é {impar}")