# 23) Peça um nome de usuário. Permita acesso apenas se o usuário for "admin" ou "professor".

while True:
    user = input("Digite o usuario: ")

    if user == "admin" or user == "professor":
        print("Acesso liberado")
        break
    else:
        print("Acesso negado")
