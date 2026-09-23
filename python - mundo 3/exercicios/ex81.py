pos = 0

valores = []
while True:
    valores.append(int(input("Digite um valor: ")))
    resp = str(input("Quer continuar? [S/N]: "))
    if resp in 'Nn':
        break

print("-=" * 20)
print(f"Você digitou {len(valores)} elementos.")
valores.sort(reverse=True)
print(f"Os valores em ordem decrescente foram: {valores}")
if 5 in valores:
    print("O número 5 está na lista.")
else:
    print("O número 5 não está na lista.")