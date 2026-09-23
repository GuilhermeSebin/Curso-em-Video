peso = float(input("Qual seu peso (kg): "))
altura = float(input("Qual sua altura (m): "))

imc = peso/(altura**2)

if imc < 18.5:
    print(f"Seu IMC é {imc:.2f}.\nVocê está abaixo do peso.")
elif 18.5 <= imc < 25:
    print(f"Seu IMC é {imc:.2f}.\nVocê está com peso ideal.")
elif 25 <= imc < 30:
    print(f"Seu IMC é {imc:.2f}.\nVocê está acima do peso.")
elif 30 <= imc < 40:
    print(f"Seu IMC é {imc:.2f}.\nVocê está com obesidade.")
else:
    print(f"Seu IMC é {imc:.2f}.\nVocê está com obesidade mórbida.")