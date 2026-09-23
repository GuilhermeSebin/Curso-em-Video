time = list()
jogador = dict()
partidas = list()

while True:
    jogador.clear()
    jogador['nome'] = str(input("Nome do jogador: "))
    total = int(input(f"Quantas partidas {jogador['nome']} jogou: "))
    partidas.clear()
    for c in range(0, total):
        partidas.append(int(input(f"Quantos gols na partida {c+1}?")))
    jogador['gols'] = partidas[:]
    jogador['total'] = sum(partidas)
    time.append(jogador.copy())
    while True:
        resp = str(input('Quer continuar [S/N]? ')).upper()[0]
        if resp in 'SN':
            break
        print("Erro. Responda apenas S ou N!")
    if resp == 'N':
        break
    
print('-' * 30)

for k, v in enumerate(time):
    print(f'{k:>4} ', end='')
    for d in v.values():
        print(f'{str(d):<15}', end='')
        
print('-' * 30)        

print(f"{jogador['nome']} jogou {len(jogador["gols"])} partidas.")
for i, v in enumerate(jogador['gols']):
    print(f'  => Na partida {i+1}, fez {v} gols.')
    
print(f"O total de gols feitos por {jogador['nome']} foi {jogador['total']} gols")


while True:
    busca = int(input("Mostrar dados de qual jogador? (999 para parar): "))
    if busca == 999:
        break
    if busca >= len(time):
        print("Erro. Jogador não existe.")
    else:
        print(f"-- Levantamento do jogador {time[busca]['nome']}:")
        for i, g in enumerate(time[busca]['gols']):
            print(f'       No jogo {i} fez {g} gols.')
    print('-'*30)
print("VOLTE SEMPRE!")