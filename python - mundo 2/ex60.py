n = int(input("Digite um número para calcular seu fatorial: "))
c = n
f = 1
while c>0:
    print(f"{n}", end='')
    print(f" x " if c > 1 else ' = ', end='')
    f *= c
    c -= 1
print(f'{f}')