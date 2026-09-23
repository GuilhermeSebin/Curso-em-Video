# Programa para verificar se votação é obrigatória, negada ou opcional

def voto(ano):
    from datetime import date
    atual = date.today().year
    idade = atual - ano
    if idade < 16:
        return f'Com de {idade} anos, o voto é negado.'
    elif 16 <= idade <= 18 or idade > 65:
        return f'Com {idade} anos, o voto é Opcional.'
    else:
        return f'Com {idade} anos, o voto é Obrigatório'
    
    
print(f"Checagem de votação: ")
print(f"Digite o ano de seu nascimento e saiba qual a condição de sua votação.")
print(f'Saiba se a votação é OBRIGATÓRIA, OPCIONAL ou NEGADA.')
ano = int(input("Digite a data de nascimento: "))

print(voto(ano))