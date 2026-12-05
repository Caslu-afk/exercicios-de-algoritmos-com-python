# 22) Peça dois números e uma operação (+, -, *, /). Utilize condicionais para realizar a operação escolhida e exibir o resultado.

while True:
    num1 = float(input("Digite um numero: "))
    num2 = float(input("Digite outro numero: "))
    opc = input("Escolha a operação (+, -, *, /, 0 - sair): ")

    match opc:
        case "+":
            print(num1 + num2)
        case "-":
            print(num1 - num2)
        case "*":
            print(num1 * num2)
        case "/":
            print(num1 / num2)
        case "0":
            print("Encerrando o sistema...")
            break
        case _:
            print("Operação inválida. Tente novamente")
