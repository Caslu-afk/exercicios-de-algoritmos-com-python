"""
Peça um caractere. Informe se ele é:
• Letra (está em "abcdefghijklmnopqrstuvwxyz")
• Número (está em "0123456789")
• Outro símbolo
"""

letra = input("Digite uma letra: ")

if letra in ("abcdefghijklmnopqrstuvwxyz"):
    print("É uma letra")
elif letra in ("0123456789"):
    print("É um numero")
else:
    print("É outro símbolo")
