valor_casa = float(input("Qual o valor da casa que deseja comprar: R$ "))
salario = float(input("Qual seu salário: R$ "))
parcela = int(input("Em quantos anos pretende pagar o valor da casa: "))

valor_parcela = valor_casa / (parcela*12)

minimo = (salario * 0.3)

print(f"Para pagar uma casa de R${valor_casa:.2f}, a prestação será de R${valor_parcela:.2f}.")

if valor_parcela >= minimo:
    print(f"Seu salário não permite fazer o empréstimo. O valor das parcelas serão de R${valor_parcela:.2f}.")
else:
    print(f"Seu empréstimo está aprovado. O valor das parcelas mensais é de R${valor_parcela:.2f}.")