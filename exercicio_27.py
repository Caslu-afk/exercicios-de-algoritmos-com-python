# Sistema de login com múltiplos perfis Peça usuário e senha. Permita acesso se:• Usuário estiver em ("admin", "user") e senha for  "1234˜

login = input("Digite o usuário: ")
senha = input("Digite a senha: ")

if login == "admin" or login == "user" and senha == "1234":
    print("Acesso liberado")
else:
    print("Usuário ou senha inválido")
