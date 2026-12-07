"""
Validação de senha básica Peça uma senha. Considere válida se:
• Contiver pelo menos um número (in "0123456789") e
• Tiver pelo menos 6 caracteres
"""

print("A senha precisa conter pelo menos 1 número e 6 caracteres")

senha = input("Valide uma senha: ")

if len(senha) >= 6 and any(numero in "0123456789" for numero in senha):
    print("Essa senha é aceita!")
else:
    print("Digite uma senha de acordo com o que pede")
