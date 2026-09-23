listanum = []
maior = 0
menor = 0
for c in range(0,5):
    listanum.append(int(input(f"Digite um número para a posição {c}: ")))
    if c == 0:
        maior = menor = listanum[c]
    else:
        if listanum[c] > maior:
            maior = listanum[c]
        if listanum[c] < menor:
            menor = listanum[c]
print(f"Você digitou {listanum}")
print(f"O maior valor digitado foi {maior}")
for i, v in enumerate(listanum):
    if v == maior:
        print(f'Posição {i} -> ',end=' ')
print(f"O menor valor digitado foi {menor}")
for i, v in enumerate(listanum):
    if v == menor:
        print(f'Posição {i} -> ', end=' ')
print('FIM')