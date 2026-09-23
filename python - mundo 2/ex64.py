num = cont = soma = 0

num = int(input("Digite um número. Digite 999 para interromper. "))
while num != 999:
    soma += num
    cont += 1
    num = int(input("Digite um número. Digite 999 para interromper."))

print(f"{cont} números foram digitados, resultando na soma de {soma}")
print("Acabou")