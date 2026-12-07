# solicitar uma placa e verificar se os 3 primeiros caracteres estao em letra e os 4 ultimos em numeros

placa = input("Digite a placa do veiculo: ").upper().strip()

if (
    len(placa) == 7
):  # verifica se a placa possui 7 caracteres. senao tiver, placa invalida
    if (
        placa[:3].isalpha() and placa[3:].isdigit()
    ):  # se os 3 primeiros digitos for letra e os 3 finais for numeros
        print("Placa válida")
    else:
        print("Placa inválida")
else:
    print("Placa inválida")
