try:
    a = int(input("Numerador: "))
    b = int(input("Denominador: "))
    r = a / b

except (ValueError, TypeError):
    print(f"Tivemos um erro com os tipos de dados digitados")
except ZeroDivisionError:
    print("Não possível dividir por ZERO")
else:
    print(f"Resultado: {r}")
finally:
    print("Volte sempre e não erre novamente. ¬¬")