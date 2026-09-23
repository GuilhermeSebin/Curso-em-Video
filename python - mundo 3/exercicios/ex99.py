# analisar maiores valores e dizer qual é o maior
def maior(*num):
    cont = maior = 0
    print('\nAnalisando os valores informados...')
    for valor in num:
        print(f"{valor}", end=', ')
        if cont == 0:
            maior = valor
        else:
            if valor > maior:
                maior = valor
        cont += 1
    print(f"O maior número é {maior}")
        
        
maior(4, 5, 10, 100, 66)
maior(7, 70, 1)
maior(99, 0)