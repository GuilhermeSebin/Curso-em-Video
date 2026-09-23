num = int(input("Digite um número e descubra se ele é primo: "))
total = 0
for c in range(1, num + 1):
    if num % c == 0:
        print('\033[33m', end=' ')
        total += 1
    else:
        print('\033[31m', end=' ')
    print(f"{c}", end=' ')
print(f"O número {num} foi divisível {total} vezes.\n")
if total == 2:
    print("Este número é primo.")
else:
    print("Este número não é primo.")