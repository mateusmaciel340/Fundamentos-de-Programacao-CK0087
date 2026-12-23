total_pessoas = 124

qtd_pessoas_grupo = 12
qtd_grupos_completos = total_pessoas // qtd_pessoas_grupo
qtd_pessoas_fora = total_pessoas % qtd_pessoas_grupo

print("Total de pessoas:", total_pessoas)
print("Quantidade de pessoas (grupo):", qtd_pessoas_grupo)

print("\nQuantidade de grupos (completos):", qtd_grupos_completos)
print("Quantidade de pessoas (sem grupo):", qtd_pessoas_fora)