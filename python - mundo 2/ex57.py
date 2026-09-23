sexo = str(input("Informe o sexo [M/F]: ")).upper().strip()[0]

while sexo not in 'MF':
    sexo = str(input("Entrada inválida. Por favor digite seu sexo: ")).upper().strip()[0]
    
print(f"Sexo {sexo} registrado com sucesso.")
