# pedir ao usuario um numero e informar se é positivo, negativo ou igual a zero

numero = float(input("Digite um numero: "))

if numero > 0:
    print("Positivo")
elif numero < 0:
    print("Negativo")
else:
    print("Igual a zero")
