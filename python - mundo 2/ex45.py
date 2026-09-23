from random import randint
from time import sleep
itens = ('Pedra', 'Papel', 'Tesoura')
computador = randint(0,2)
print("------------JOKENPO------------")
print('''Jogadas:
[0] - Pedra
[1] - Papel
[2] - Tesoura''')
jogador = int(input("Faça sua jogada: "))

print("JO")
sleep(1)
print("KEN")
sleep(1)
print("PO")

print('=-' * 15)
print(f"Você escolheu {itens[jogador]}")
print(f"O computador escolheu {itens[computador]}")

if computador == 0:
    if jogador == 0:
        print("Empate!")
    elif jogador == 1:
        print("Jogador GANHOU!")
    elif jogador == 2:
        print("Jogador PERDEU!")
    else:
        print("Jogada inválida!")
elif computador == 1:
    if jogador == 0:
        print("Jogador PERDEU!")
    elif jogador == 1:
        print("EMPATE!")
    elif jogador == 2:
        print("Jogador GANHOU!")
    else:
        print("Jogada inválida!")    
elif computador == 2:
    if jogador == 0:
        print("Jogador GANHOU!")
    elif jogador == 1:
        print("Jogador PERDEU!")
    elif jogador == 2:
        print("EMPATE!")
    else:
        print("Jogada inválida!")    
else:
    print("Jogada inválida!")
print('=-' * 15)


