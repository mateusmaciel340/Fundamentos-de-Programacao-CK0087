ano = 2026
tempo = 0
idade = 25

print("Antes da primeira atualização:")
print("ano:", ano, "/ tempo:", tempo, "/ idade:", idade)

tempo = 28
ano = ano + tempo
idade = idade + tempo

print("\nDepois da primeira atualização:")
print("ano:", ano, "/ tempo:", tempo, "/ idade:", idade)

tempo, ano, idade = tempo + 12, ano + tempo, idade + tempo

print("\nDepois da segunda atualização:")
print("ano:", ano, "/ tempo:", tempo, "/ idade:", idade)