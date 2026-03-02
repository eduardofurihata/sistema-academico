# Módulo de Cálculo de Médias

def calcular_media(notas):
    if not notas:
        print("Lista de notas vazia.")
        return 0
    media = sum(notas) / len(notas)
    return media

def verificar_aprovacao(media, nota_corte=6.0):
    if media >= nota_corte:
        print(f"Aprovado com média {media:.1f}")
    else:
        print(f"Reprovado com média {media:.1f}")
