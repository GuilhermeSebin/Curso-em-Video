preco = float(input("Valor da compra: R$ "))

pagamento = int(input(''' Forma de pagamento:
[1] - Dinheiro/cheque
[2] - À vista no cartão
[3] - Até 2x no cartão
[4] - Acima de 2x no cartão

Qual a forma de pagamento: '''))

if pagamento == 1:
    total = preco - (preco*0.1)
    print(f"Sua compra foi de R${preco}.\nO total será R${total:.2f}.")
elif pagamento == 2:
    total = preco - (preco*0.05)
    print(f"Sua compra foi de R${preco}.\nO total será R${total:.2f}.")
elif pagamento == 3:
    total = preco
    parcela = total / 2
    print(f"Sua compra foi de R${preco} parcelada em 2x de R${parcela}.\nO total será R${total:.2f}.")
elif pagamento == 4:
    total = preco + (preco*0.2)
    totalparcelas = int(input("Qual o número de parcelas: "))
    parcela = total / totalparcelas
    print(f"Sua compra foi de R${preco}.\nSua compra será parcelada em {totalparcelas}x de {parcela}.\nO total será R${total:.2f}.")
else:
    print("Opção inválida. Tente novamente.")


