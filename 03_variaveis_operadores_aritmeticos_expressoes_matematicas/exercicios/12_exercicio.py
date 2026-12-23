numero = 905

# 1. Extraia os dígitos usando // e %
centenas = numero // 100
dezenas = (numero // 10) % 10
unidades = numero % 10

# 2. Some os dígitos
soma_digitos = centenas + dezenas + unidades

# 3. Construa o número invertido (ex: 847 -> 748)
numero_invertido = int(f"{unidades}{dezenas}{centenas}")

print("Centenas:", centenas)
print("Dezenas:", dezenas)
print("Unidades:", unidades)
print("Soma dos dígitos:", soma_digitos)
print("Número invertido:", numero_invertido)