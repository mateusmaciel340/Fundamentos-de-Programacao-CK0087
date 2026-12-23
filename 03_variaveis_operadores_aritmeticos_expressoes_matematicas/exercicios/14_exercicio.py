a = 1
b = 200

# a = 1, b = 200
print("Antes: a =", a, "| b =", b)

# a = 1 + 200, a = 201
a = a + b

# b = 201 - 200, b = 1
b = a - b

# a = 201 - 1, a = 200
a = a - b

# a = 200, b = 1
print("Depois: a =", a, "| b =", b)