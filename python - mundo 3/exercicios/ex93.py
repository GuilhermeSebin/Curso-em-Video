jogador = dict()
partidas = list()
jogador['nome'] = str(input("Nome do jogador: "))
total = int(input(f"Quantas partidas {jogador['nome']} jogou: "))

for c in range(0, total):
    partidas.append(int(input(f"Quantos gols na partida {c+1}?")))
jogador['gols'] = partidas[:]
jogador['total'] = sum(partidas)
print(jogador)
for k, v in jogador.items():
    print(f'{k} ===>  {v}')
    
print(f"{jogador['nome']} jogou {len(jogador["gols"])} partidas.")
for i, v in enumerate(jogador['gols']):
    print(f'  => Na partida {i+1}, fez {v} gols.')
    
print(f"O total de gols feitos por {jogador['nome']} foi {jogador['total']} gols")