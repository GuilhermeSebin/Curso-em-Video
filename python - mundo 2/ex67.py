while True:
    num = int(input("Digite um número para saber a tabuada.\nDigite um número negativo para encerrar: "))
    if num < 0:
        break
    for c in range(1,11):
        print(f'{num} x {c} = {num*c}')