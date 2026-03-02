# Módulo de Cadastro de Alunos

alunos = []

def cadastrar_aluno(nome, matricula):
    aluno = {"nome": nome, "matricula": matricula, "notas": []}
    alunos.append(aluno)
    print(f"Aluno {nome} (matrícula {matricula}) cadastrado com sucesso!")
    return aluno

def listar_alunos():
    if not alunos:
        print("Nenhum aluno cadastrado.")
        return
    for a in alunos:
        print(f"  - {a['nome']} | Matrícula: {a['matricula']}")
