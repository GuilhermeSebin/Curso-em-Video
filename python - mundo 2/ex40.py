n1 = float(input("Primeira nota: "))
n2 = float(input("Segunda nota: "))

media = (n1+n2)/2

if media < 5.0:
    print(f"Sua media é {media} e você foi reprovado.")
elif 7 > media >= 5.0:
    print(f"Sua média é {media} e você está em recuperação.")
else:
    print(f"Sua média é {media} e você foi aprovado.")