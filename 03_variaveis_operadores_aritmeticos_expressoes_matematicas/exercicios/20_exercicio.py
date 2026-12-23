hora_inicio = 21
minuto_inicio = 45
minutos_passados = 3730

total_minutos = hora_inicio * 60 + minuto_inicio + minutos_passados

# Escreva os cálculos abaixo
dias_passados = total_minutos // 1440
hora_final = (total_minutos - dias_passados * 1440) // 60
minuto_final = total_minutos - (dias_passados * 1440 + hora_final * 60)

print("Dias passados:", dias_passados)
print("Horário de término:", hora_final, "h", minuto_final, "min")