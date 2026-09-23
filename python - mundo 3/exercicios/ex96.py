# Controle de terrenos

def area(larg, comp):
    
    area = larg * comp
    print(f"A área do terreno {larg:.2f}m x {comp:.2f}m, é de {area:.2f} m².")
    

print("Controle de terrenos")
print('-' * 30)
larg = float(input("Qual a largura do terreno em m: "))
comp = float(input("Qual o comprimento do terreno em m: "))
area(larg, comp)
    
