# Solicitar um nuemro inteiro e informa se ele é par ou impar
while True:
    numero = int(input("Digite um numero inteiro: "))
    res = numero % 2

    if res == 0:
        print("Par")
    else:
        print("Impar")
