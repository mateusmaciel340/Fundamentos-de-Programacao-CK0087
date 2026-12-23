n = 5892

# Escreva a expressão para rotacionar o número
n_rotacionado = int(f'{n % 10}{n // 10}')

print("Original:", n)
print("Rotacionado:", n_rotacionado)