# Em cada item, substitua 'Substitua aqui' por uma expressão matemática.
# Não introduza variáveis nesta célula de código.
# Não responda mentalmente, use os operadores aritméticos!

# Item A: Uma pesquisa de campo tem 100 questionários para serem separados em pilhas de 11.
# Quantas pilhas completas serão formadas? Quantos questionários sobram?
pilhas_completas = 100 // 11
questionarios_sobrando = 100 % 11

print("A)")
print("pilhas_completas:", pilhas_completas)
print("questionarios_sobrando:", questionarios_sobrando)

# Item B: Uma prova tem 60 questões e uma pessoa
# precisa acertar 70% delas para ser aprovada.
# Quantas questões ela precisa acertar?
questoes_necessarias = 0.7 * 60

print("\nB)")
print("Ele precisa acertar", int(questoes_necessarias), "questões!")

# Item C: A nota final de uma disciplina é calculada pela média aritmética de 3 notas.
# Calcule a nota final de uma pessoa que tirou notas 7.5, 9 e 6, respectivamente.

print("\nC)")
nota_final = (7.5 + 9 + 6) / 3
print("nota_final:", nota_final)

# Item D: Uma população de 100 indivíduos dobra de tamanho a cada ano.
# Qual será o tamanho da população após 3 anos? E após 10 anos?

print("\nD)")
populacao_apos_3_anos = 100 * 2 ** 3
print("Depois de 3 anos:", populacao_apos_3_anos)

populacao_apos_10_anos = 100 * 2 ** 10
print("Depois de 10 anos:", populacao_apos_10_anos)

# Item E: O número 10 é par e o número 7 é ímpar.
# Calcule o resto da divisão de cada um por 2.
resto_10_por_2 = 10 % 2
resto_7_por_2 = 7 % 2

print("\nE)")
print(10, "%", 2, "=", resto_10_por_2)
print(7, "%", 2, "=", resto_7_por_2)

# Item F: O IMC (Índice de Massa Corporal) é calculado
# dividindo a massa em kg pela altura ao quadrado em metros.
# Calcule o IMC de uma pessoa com 70 kg e 1m e 70cm de altura.
imc = 70 / 1.70 ** 2

print("\nF)")
print("Peso:", 70, "kg / Altura:", 1.70, "cm", "/ IMC:", imc)

# Item G: Um produto custa R$ 80,00 e está com 25% de desconto.
# Qual o valor do desconto? Qual o preço final?
valor_desconto = 80.00 * 0.25
preco_final = 80.00 - valor_desconto

print("\nG)")
print("Valor do desconto: R$", valor_desconto)
print("Preço final: R$", preco_final)

# Item H: Um ônibus percorreu 90 km em 1,5 h.
# Qual a velocidade média em km/h? E em m/s?
velocidade_media_km_h = 90 / 1.5
velocidade_media_m_s = (90 / 1.5) / 3.6

print("\nH)")
print("km/h:", velocidade_media_km_h)
print("m/s:", velocidade_media_m_s)

# Item I: Quantos segundos tem 1 ano? Considere 1 ano = 365 dias.
segundos_em_1_ano = 60 * 60 * 24 * 365

print("\nI)")
print("Quantidade de segundos em um ano:", segundos_em_1_ano)