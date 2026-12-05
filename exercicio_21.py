user_valido = "admin"
senha_valida = "1234"

while True:
    user = input("Digite seu login: ")
    senha = input("Digite sua senha: ")

    if user != user_valido or senha != senha_valida:
        print("Acesso negado!")
    else:
        print("Acesso permitido")
        break
