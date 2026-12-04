# Calcular o valor total de uma compra

nome_produto = input("Nome do produto que deseja comprar: ")
quantidade = int(input("Qual a quantidade comprada? "))
preco_unitario = float(input("Qual o valor unitário do produto? "))

valor_total = preco_unitario * quantidade

print(f"""
Produto: {nome_produto}
Quantidade: {quantidade}
Preço unitário: R${preco_unitario}
Valor total a pagar: R${valor_total}
""")
