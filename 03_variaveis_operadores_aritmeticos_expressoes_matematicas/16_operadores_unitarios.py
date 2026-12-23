from token import NUMBER

numero1 = 12
numero2 = 5

print("Processo aditivo:")

# -12 + 5 = -7
print(-numero1, "+", numero2, "=", (-numero1 + numero2))

# 12 + 5 = 17
print(numero1, "+", numero2, "=", (numero1 + numero2))

# 12 + -5 = 7
print(numero1, "+", -numero2, "=", (numero1 + -numero2))

print("\nProcesso multiplicativo:")

# -12 * 5 = -60
print(-numero1, "*", numero2, "=", (-numero1 * numero2))

# 12 * 5 = 60
print(numero1, "*", numero2, "=", (numero1 * numero2))

# (-12) * (-5)
print(-numero1, "*", -numero2, "=", (-numero1 * -numero2))