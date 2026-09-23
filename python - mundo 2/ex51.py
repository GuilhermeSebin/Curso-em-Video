num = int(input("Digite o primeiro termo: "))
razao = int(input("Qual a razão da PA? "))
decimo = num + (10-1)* razao
for i in range(num, decimo + razao, razao):
    print(i, end='->')
print("Acabou")