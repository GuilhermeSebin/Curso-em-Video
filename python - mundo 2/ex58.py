from random import randint

computador = randint(0,10)

print("Sou seu computador. Pensei em um número entre 0 e 10. Tente adivinhar qual foi o número.")
acertou = False
palpite = 0

while not acertou:
    jogador = int(input("Qual seu palpite? "))
    palpite += 1
    if jogador == computador:
        acertou == True
        print(f"Acertou com {palpite} tentativas.")
        break
    else:
        if jogador < computador:
            print("Mais!!!")
        elif jogador > computador:
            print("Menos!!!")
