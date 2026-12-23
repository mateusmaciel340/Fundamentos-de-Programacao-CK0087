total_segundos = 56780

horas = total_segundos // 3600
minutos = (total_segundos // 60) % 60
segundos = total_segundos % 60

print(horas, "horas,", minutos, "minutos e", segundos, "segundos")