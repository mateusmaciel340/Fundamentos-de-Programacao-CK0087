itens = 30
capacidade = 5

# Encontre a fórmula geral que funciona tanto para 17 quanto para 15, 20, 21, etc.
caminhoes_necessarios = (itens + capacidade - 1) // capacidade

print("Caminhões necessários:", caminhoes_necessarios)