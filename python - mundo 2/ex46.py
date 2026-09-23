from time import sleep
num = int(input("A partir de qual número deseja realizar a contagem regressiva? "))

for c in range(num, -1, -1):
    print(c)
    sleep(1)
print("Contagem regressiva terminada.")