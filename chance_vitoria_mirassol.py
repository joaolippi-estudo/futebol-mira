# Função principal
def calcular_chance_vitoria():
    # Variáveis
    vitorias_mirassol = int(input("Quantas vitórias o Mirassol teve nos últimos 5 jogos? (0 a 5): "))
    resultado_primeiro_turno = input("Qual foi o resultado do primeiro turno contra o mesmo adversário? (vitoria, empate, derrota): ").strip()
    mando = input("O Mirassol joga em casa? (sim ou nao): ").strip()
    mirassol_posicao = int(input("Qual a posição do Mirassol na tabela? (1 a 20): "))
    adversario_posicao = int(input("Qual a posição do adversário na tabela? (1 a 20): "))
    derrotas_adversario = int(input("Quantas derrotas o adversário teve nos últimos 5 jogos? (0 a 5): "))
    
    # Variável para armazenar a chance inicial
    chance = 0

    # Cálculo baseado nas variáveis
    chance += vitorias_mirassol * 15
    
    if resultado_primeiro_turno == "vitoria":
        chance += 25
    elif resultado_primeiro_turno == "empate":
        chance += 10

    if mando == "sim":
        chance += 10

    if mirassol_posicao < adversario_posicao:
        chance += 10

    chance -= derrotas_adversario * 10
    
    if chance > 100:
        chance = 100
    elif chance < 0:
        chance = 0

    # Exibindo o resultado
    print(f"\n>> Chance estimada de vitória do Mirassol: {chance}%")

# Chamando a função para executar o código
if __name__ == "__main__":
    print("=== Agente Especializado: Chance de Vitória do Mirassol ===")
    calcular_chance_vitoria()
