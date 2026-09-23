r1 = float(input("Segmento 1: "))
r2 = float(input("Segmento 2: "))
r3 = float(input("Segmento 3: "))



if r1 < r2 + r3 and r2 < r1 + r3 and r3 < r1 + r2:
    print("Os segmentos PODEM formar um triângulo.", end="")
    if r1 == r2 and r2 == r3:
        print("EQUILÁTERO.")
    elif r1 == r2 or r1 == r3:
        print("ISÓSCELES.")
    else:
        print("ESCALENO.")
    
else:
    print("Os segmentos NÃO podem formar um triângulo.")

