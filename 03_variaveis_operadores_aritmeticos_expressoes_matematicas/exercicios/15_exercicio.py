# Previsões:
# 10 / 2 -> 5.0 => float
# 10 // 2 -> 5 => int
# 10 % 2 -> 10 = 2 * 5 + r => r = 10 - 10 => r = 0 => int
# 2 ** 0.5 -> 2 ** 1/2 => \sqrt{2} = 1.41 => float
# 7 + 3.0 -> 10.0 => float
# "7" + "3" -> "73" => str

print(type(10 / 2))
print(type(10 // 2))
print(type(10 % 2))
print(type(2 ** 0.5))
print(type(7 + 3.0))
print(type("7" + "3"))