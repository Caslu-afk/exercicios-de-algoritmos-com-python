# Receba a idade de uma pessoa e informa se é maior ou menor de idade

try:
    idade = int(input("Digite sua idade: "))

    if idade < 0:
        print("Digite uma idade válida")
    elif idade >= 18:
        print("Maior de idade!")
    else:
        print("Menor de idade")
except ValueError:
    print("Digite apenas numeros positivos")
