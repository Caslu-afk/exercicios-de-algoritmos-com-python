# solicite um numero e informe se ele esta entre 1 e 10 e não é 5 nem 7

numero = int(input("Digite um numero: "))

if numero in range(1, 11) and numero not in (
    5,
    7,
):  # se numero entra dentro do range 1 ao 10 e numero nao é 5 ou 7 = True
    print(f"Numero {numero}, é aceito")
else:
    print(f"O {numero} não é aceito")
