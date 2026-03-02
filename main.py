# Sistema de Controle Acadêmico
# Autor: Eduardo Furihata

from cadastro import cadastrar_aluno, listar_alunos

def menu_principal():
    print("=== Sistema Acadêmico ===")
    print("1. Cadastrar aluno")
    print("2. Listar alunos")
    print("3. Calcular média")
    print("4. Sair")

if __name__ == "__main__":
    menu_principal()
