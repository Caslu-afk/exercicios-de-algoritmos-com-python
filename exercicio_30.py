"""
Solicite o cargo ("admin", "editor", "visitante") e a ação ("ler", "editar", "excluir").
Permita:
• "admin": todas as ações
• "editor": apenas "ler" e "editar"
• "visitante": apenas "ler" (Use in e operadores lógicos)
"""

cargo = input("Digite o seu cargo: ").lower()
acao = input("Qual ação deseja? (ler, editar e excluir): ").lower()

if cargo == "admin":
    print(f"O acesso de {cargo} está liberado para ler, editar e excluir")
elif cargo == "editor" and acao in ("ler", "editar"):
    print(f"O cargo de {cargo} está liberado somente para leitura e edição")
elif cargo == "visitante" and acao in ("ler"):
    print(f"O cargo de {cargo} está liberado somente para leitura")
else:
    print("Digite um cargo e função válida")
