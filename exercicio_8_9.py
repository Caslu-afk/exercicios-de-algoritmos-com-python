# solicite dois numeros e apresente a soma, subtração, multiplicação e divisão \ usando função para organizar

n1 = int(input("Digite o primeiro numero: "))
n2 = int(input("Digite o segundo numero: "))


def somar(n1, n2):
    return n1 + n2


def subtrair(n1, n2):
    return n1 - n2


def multiplicar(n1, n2):
    return n1 * n2


def dividir(n1, n2):
    try:
        return n1 / n2
    except ZeroDivisionError:
        return "Indefinido - Divisao por zero não é possível"


def divisao_inteira(n1, n2):
    try:
        return n1 // n2
    except ZeroDivisionError:
        return "Indefinido - Divisao por zero não é possível"


def resto_divisao(n1, n2):
    try:
        return n1 % n2
    except ZeroDivisionError:
        return "Indefinido - Divisao por zero não é possível"


def potencia(n1, n2):
    return n1**n2


print(f"""
Soma = {somar(n1, n2)}
Subtração = {subtrair(n1, n2)}
Multiplicação = {multiplicar(n1, n2)}
Divisão = {dividir(n1, n2)}
Divisão inteira = {divisao_inteira(n1, n2)}
Resto da divisão = {resto_divisao(n1, n2)}
Potência = {potencia(n1, n2)}
""")
