while True:
    letra = input("Digite uma letra: ").lower()

    if len(letra) != 1:
        print("Digite apenas uma letra!")
    elif letra in "aeiou":
        print(f"{letra} é vogal")
    else:
        print("Não é uma vogal")
