num = int(input("Escolha um número e veja a contagem dos números de 1 até o número digitado: "))

for i in range(1, num+1, 2):
    print(i, end='')
    print('.')
print("Fim!")