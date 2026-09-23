primeiro = int(input("Digite o primeiro termo: "))
razao = int(input("Qual a razão da PA? "))
termo = primeiro
cont = 1
total = 0
mais = 10

while mais != 0:
    total = total + mais
    while cont <= total:
        print(f'{termo} -> ', end='')
        termo += razao
        cont += 1
    print('pausa')
    mais = int(input("Quantos termos você quer mostrar a mais? Digite 0 se quiser parar."))
print(f"Progressão finalizada com {termo} termos.")
print("Fim")