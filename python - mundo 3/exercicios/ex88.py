#Sorteio da mega-sena
#Quantos jogos?
#Sortear os números aleatóriamente

from random import randint

tot = 1
lista = list()
jogos = list()
cont = 0
quant = int(input("Quantos jogos deseja fazer?"))

while tot <= quant:
    cont = 0
    while True:
        num = randint(1, 60)
        if num not in lista:
            lista.append(num)
            cont += 1
        if cont >= 6:
            break

    lista.sort()
    jogos.append(lista[:])
    lista.clear()
    tot += 1
print(f"Números sorteados foram:")
        
for i, l in enumerate(jogos):
    print(f"Jogo {i+1}: {l}")
