valor_compra = float(input("Valor da compra: "))

desconto10 = valor_compra * 0.9
desconto20 = valor_compra * 0.8

if valor_compra < 0:
    print("Digite um valor de compra válido")

elif valor_compra <= 100:
    print(f"Total da compra {valor_compra:.2f} sem desconto")
elif valor_compra >= 101 and valor_compra <= 500:
    print(f"Total de compra com desconto de 10%: {desconto10:.2f}")
elif valor_compra >= 501:
    print(f"Total da compra com desconto de 20%: {desconto20:.2f}")
else:
    print("Encerrando o sistema")
