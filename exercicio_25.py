# 25) Entrada permitida Solicite a idade e se possui documento ("sim"/"não"). Permita entrada se: • Idade ≥ 18 e resposta estiver em ("sim", "Sim").

idade = int(input("Digite sua idade: "))
documento = input("Possui documento? (sim / não): ").lower().strip()


if idade >= 18 and documento in ("sim", "s"):
    print("Entrada liberada!")
else:
    print("Entrada não permitida")
