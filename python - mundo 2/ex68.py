#jogo do par ou ímpar

from random import randint
vitoria = 0
while True:
    jogador = int(input("Escolha um número para jogar: "))
    computador = randint(0,11)
    total = jogador + computador
    tipo = ' '
    while tipo not in "PI":
        tipo = str(input("Par ou Ímpar? [P/I]: ")).strip().upper()
        print(f"Você jogou {jogador} e o computador jogou {computador}. O total foi {total}.")
        print(f"Deu PAR!" if total % 2 == 0 else "Deu ÍMPAR!")
    if tipo == "P":
        if total % 2 == 0:
            print('Você venceu!')
            vitoria += 1
        else:
            print("O computador ganhou!")
            break
    elif tipo == 'I':
        if total % 2 == 0:
            print("Você venceu!")
        else:
            print("Você perdeu!")
            break
print(f"Você jogou {jogador} e o computador jogou {computador}. O total foi {total}.")

