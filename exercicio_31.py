"""
Sistema de recomendação com múltiplas condições
Pergunte:
• Interesse: "tecnologia", "arte" ou "esportes"
• Nível: "iniciante" ou "avançado"
Regras:
• Se interesse estiver em ("tecnologia", "arte") e nível for "iniciante" → "Curso
básico"
• Se interesse estiver em ("tecnologia", "arte") e nível for "avançado" → "Curso
avançado"
• Caso contrário → "Curso geral"
"""

interesse = input(
    "Qual area voce tem interesse: [tecnologia, arte ou esportes]? "
).lower()
nivel = input(
    "Dentre o interesse escolhido, como esta o nivel? [iniciante ou avançado]? "
).lower()

match interesse, nivel:
    case (("tecnologia" | "arte"), "iniciante"):
        print("Curso básico")
    case (("tecnologia" | "arte"), "avançado"):
        print("Curso avançado")
    case _:
        print("Curso geral")


# interesse = input(
#     "Qual das areas voce tem interesse: [tecnologia, arte ou esportes]? "
# ).lower()
# nivel = input(
#     "Dentre o interesse escolhido, como esta o nivel? [iniciante ou avançado]? "
# ).lower()

# if interesse in ("tecnologia", "arte") and nivel == "iniciante":
#     print("Com base nas informações escolhidas, o seu curso é Básico")
# elif interesse in ("tecnologia", "arte") and nivel == "avançado":
#     print("Com base nas informações escolhidas, o seu curso é Avançado")
# else:
#     print("Com nase nas informaçÕes escolhidas, o seu curso é Geral")
