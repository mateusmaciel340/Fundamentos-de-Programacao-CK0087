tempo = 0
ano = 2087
idade = 86

print("Antes da primeira atualização:")
print("tempo:", tempo, "/ ano:", ano, "/ idade:", idade)

tempo = 45
ano = ano - tempo
idade = idade - tempo

print("\nDepois da primeira atualização:")
print("tempo:", tempo, "/ ano:", ano, "/ idade:", idade)

tempo, ano, idade = tempo - 15, ano - tempo, abs(idade - tempo)

print("\nDepois da segunda atualização:")
print("tempo:", tempo, "/ ano:", ano, "/ idade:", idade)