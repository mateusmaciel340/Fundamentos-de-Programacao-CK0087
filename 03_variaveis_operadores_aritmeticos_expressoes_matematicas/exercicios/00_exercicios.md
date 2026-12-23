# Exercícios - Capítulo 03: Variáveis, operadores aritméticos e expressões matemáticas

## Exercício 1: Nomes de variáveis

### Item A
Dentre as opções de nome abaixo, escolha o único válido como identificador de variável e crie uma variável com tal nome (o valor da variável pode ser um número qualquer).

Opções:
*   `1_nota`
*   `nota final`
*   `nota_final`
*   `nota-final`
*   `nota#final`

### Item B

O nome `oi?` não é válido como identificador de variável no Python.
O código abaixo dará erro? Justifique sua resposta mentalmente antes de executar.

---

## Exercício 2: variáveis e tipos
Crie três variáveis separadas:
1. Uma chamada `nome_aluno` contendo o nome de uma pessoa (texto).
2. Uma chamada `idade_aluno` contendo uma idade (número inteiro).
3. Uma chamada `estudante_matriculado` contendo o valor lógico verdadeiro (booleano).

Em seguida, exiba o tipo de cada uma dessas variáveis utilizando o comando `print(type(...))`.

---

## Exercício 3: Média de Notas
Um aluno realizou duas provas.
* A primeira nota foi `7.5` (guarde na variável `nota_prova_um`).
* A segunda nota foi `8.5` (guarde na variável `nota_prova_dois`).

Crie uma terceira variável chamada `media_aluno` que calcule a média aritmética simples dessas duas notas. Exiba o resultado final usando o comando `print(media_aluno)`.

---

## Exercício 4: `x = y` versus `x = 'y'`

Antes de executar, tente prever: o que o código abaixo vai mostrar? Qual é a diferença entre `x = y` e `x = 'y'`?

Execute a célula abaixo e confira se sua previsão estava certa.

[ALGUMA COISA]

O que mudaria se trocássemos `y = 3` por `y = '3'`?

Antes de executar, tente prever. Use a célula abaixo para testar.

---

## Exercício 5: prevendo tipos

Antes de executar, escreva em um comentário qual tipo você acha que cada valor abaixo tem. Depois use `print(type(...))` para conferir.

Valores:

*   `7`
*   `"7"`
*   `7.0`
*   `"sete"`
*   `True`
*   `"True"`

---

## Exercício 6: atualizando o valor de uma variável

Uma urna de pesquisa começa com 150 fichas. A cada rodada, retiram-se 7 fichas.

São feitas 3 retiradas. Exiba o valor antes da primeira retirada e depois de cada uma das 3 retiradas.

Seu código deve funcionar para qualquer inteiro `numero_de_fichas`  21. Teste trocando `150` por `444`.

---

### Exercício 7: prevendo o resultado de expressões

Calcule as expressões abaixo mentalmente, anotando os resultados. Depois execute a célula para conferir.

*   `2 + 3 * 4`
*   `(2 + 3) * 4`
*   `2 ** 3 + 1`
*   `2 ** (3 + 1)`
*   `10 - 4 / 2`
*   `(10 - 4) / 2`
*   `10 / 2 * 3`
*   `10 / (2 * 3)`

---

### Exercício 8: trocando valores entre variáveis

Considere `a = 10` e `b = 20`. Escreva um código que troque os valores, de modo que ao final `a` valha 20 e `b` valha 10. Seu código deve funcionar até mesmo se alterarmos os valores iniciais 10 e 20. Ou seja, se `a` é inicialmente 5 e `b` é inicialmente 15, então `a` valerá 15 e `b` valerá ao final da troca.

Há várias soluções possíveis. Tente uma solução que define outra variável!

---

### Exercício 9: prevendo o valor de variáveis encadeadas

Antes de executar, tente prever o valor de cada variável do código abaixo. Depois execute a célula e confira se suas previsões estavam certas.

---

### Exercício 10: operadores aritméticos

Siga as instruções da célula de código para responder às perguntas.

---

### Exercício 11: Precedência e associatividade

Vimos que `**` tem prioridade sobre `*`, `/`, `//`, `%`, que por sua vez têm prioridade sobre `+` e `-`. Já a exponenciação é associativa à direita, ou seja, `2 ** 3 ** 2` é interpretado como `2 ** (3 ** 2)`, e não `(2 ** 3) ** 2`. Os outros operadores (`+`, `-`, `*`, `/`, `//`, `%`) são associativos à esquerda, ou seja, `8 / 4  / 2` é `(8 / 4) / 2`, e não `8 / (4 / 2)`.

Além disso, note que `+`/`-` podem ser operadores unários: `+3` (unário), `-4` (unário), `-(2+5)` (`-` unário, `+` binário), `-2+5` (`-` unário, `+` binário). Quando unários, `+`/`-` têm precedência sobre `*`, `/`, `//`, `%`.

Antes de executar, calcule mentalmente o valor de cada expressão abaixo e anote em comentários. Depois execute e confira.

---

### Exercício 12: Extraindo e remontando dígitos

Dado o número `847`, use os operadores `//` e `%` para:

1. Extrair o dígito das centenas (8), o das dezenas (4) e o das unidades (7).
2. Calcular a soma dos dígitos (8 + 4 + 7 = 19).
3. Construir o número invertido (748).

Seu código deve funcionar para qualquer número de 3 dígitos. Teste trocando `847` por `123` e depois por `905`.

---

### Exercício 13: Conversão de tempo

Um vídeo tem `98765` segundos de duração. Converta esse valor para horas, minutos e segundos, usando `//` e `%`.

Exemplo: `3661` segundos = 1 hora, 1 minuto e 1 segundo.

Seu código deve funcionar para qualquer inteiro `total_segundos`. Teste trocando `98765` por `3661`.

---

### Exercício 14: o que está acontecendo?

Explique o que o código abaixo faz. Teste com vários inteiros `a` e `b`. Depois, justifique por que funciona.

---

### Exercício 15: Prevendo tipos de expressões

Antes de executar, escreva em comentários qual **tipo** cada expressão produz. Depois confira com `print(type(...))`.

*   `10 / 2`
*   `10 // 2`
*   `10 % 2`
*   `2 ** 0.5`
*   `7 + 3.0`
*   `"7" + "3"`

---

### Exercício 16: Caixa eletrônico

Um caixa eletrônico precisa sacar o valor de \$ 287,00 usando o menor número possível de cédulas de \$ 100, \$ 50, \$ 20, \$ 10, \$ 5, \$ 2 e \$ 1.

Use `//` e `%` para calcular quantas cédulas de cada valor serão entregues.

Seu código deve funcionar para qualquer valor inteiro. Teste com `287`, depois com `153` e `1000`.

---

### Exercício 17: Previsão de valor e tipo

Analise o código abaixo **antes de executar** e preveja o valor e o tipo de cada variável ao final. Depois execute e confira.

---

### Exercício 18: Arredondamento para cima

A divisão inteira `a // b` sempre arredonda para baixo. Em problemas de logística, frequentemente precisamos arredondar para cima.

**Exemplo:** Você tem `itens = 17` caixas para transportar em caminhões que comportam `capacidade = 5` caixas cada.
- A divisão inteira dá `17 // 5 = 3`, mas 3 caminhões comportam só 15 caixas, deixando 2 de fora. O número correto de caminhões necessários é 4.
- Se fossem `15` itens, `15 // 5 = 3` (exatamente 3 caminhões).

Escreva uma **única expressão matemática** usando apenas `//`, `+`, `-` que calcule o teto da divisão `(itens / capacidade)` para quaisquer inteiros positivos `itens` e `capacidade`.

---

### Exercício 19: Máximo de dois números

O Python tem uma função builtin `max` que calcula o máximo de dois números. Apenas como exercício, em vez de usá-la, tente encontrar o maior valor entre `a` e `b` seguindo a estratégia abaixo:

> O valor absoluto de um número $x$ pode ser obtido através da raiz quadrada do seu quadrado: $|x| = \sqrt{x^2} = (x^2)^{0.5}$. Aplique a fórmula: $\max(a, b) = \frac{a + b + |a - b|}{2}$.

---

### Exercício 20: Relógio global

Um servidor web iniciou um processo no horário `hora_inicio = 21` e `minuto_inicio = 45`.
O processo demorou `minutos_passados = 3730` minutos para ser concluído.

Utilizando apenas os operadores aritméticos (`+`, `*`, `//`, `%`):
1. Calcule quantos dias completos se passaram.
2. Calcule a hora final (no formato 0 a 23).
3. Calcule o minuto final (no formato 0 a 59).

---

### Exercício 21: Rotação cíclica de dígitos

Dado um número inteiro positivo de 4 dígitos `n = 5892`, construa uma expressão que realize uma rotação cíclica para a direita, movendo o último dígito para a primeira posição.

Exemplo:
- `5892` $\rightarrow$ `2589`
- `1234` $\rightarrow$ `4123`
- `9001` $\rightarrow$ `1900`

Utilize apenas `//`, `%`, `*` e `+`. Seu código deve funcionar para qualquer número de 4 dígitos.

---