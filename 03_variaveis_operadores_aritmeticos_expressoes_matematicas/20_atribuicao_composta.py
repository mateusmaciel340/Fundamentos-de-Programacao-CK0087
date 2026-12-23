numero = 4
print("numero:", numero)

print("\nAtribuição Composta:")

# numero = 4 + 2, numero = 6
numero += 2
print(4, "+", 2, "=", numero)

# numero = 6 - 3, numero = 3
numero -= 3
print(6, "-", 3, "=", numero)

# numero = 3 * 4, numero = 12
numero *= 4
print(3, "*", 4, "=", numero)

# numero = 12 / 4, numero = 3.0
numero /= 4
print(12, "/", 4, "=", numero)

# numero = 3.0 + 4 => numero = 7.0
numero = numero + 4

# numero = 7.0 // 2 => numero = 3.5 => 3.0
numero //= 2
print(7, "//", 2, "=", numero)

# numero = 3.0 % 2 => 3 = 2 * 1 + r => r = 3 - 2 => r = 1.0
numero %= 2
print(3, "%", 2, "=", numero)