# MaxMin Select — FPAA

Implementação do algoritmo de **seleção simultânea do maior e do menor** (MaxMin Select) usando **divisão e conquista**, em Python, com **contagem de comparações** e **relatório técnico** embutido.

---

##  Descrição do projeto

Dado um vetor de `n` números, queremos obter **min** e **max** com o **menor número de comparações** possível.  
A abordagem adotada é recursiva:

1. **Dividir** o vetor em duas metades.
2. Resolver recursivamente cada metade, retornando `(min, max, comps)`.
3. **Combinar** os resultados com **apenas 2 comparações**:  
   - `min_final = min(min_esq, min_dir)`  
   - `max_final = max(max_esq, max_dir)`

### Base cases
- `n = 1`: `(x, x)` e **0** comparações.  
- `n = 2`: **1** comparação para decidir `(min, max)`.

Com esse desenho, o número de comparações é **linear** e, de forma exata, vale `T(n) = ⌈3n/2⌉ − 2` para `n ≥ 2` (ver prova abaixo).

---

##  Como executar

Pré‑requisitos: **Python 3.8+**

```bash
# Opção A: passar os números em uma única string
python main.py "3 9 -5 10 7 1 2"

# Opção B: sem argumentos → roda uma demo com casos de teste
python main.py
```

Saída típica:
```
min=-5, max=10, comparacoes=??
```

---

## Lógica do algoritmo 

Arquivo: `main.py`

- `maxmin_dc(arr)`:
  - Se `n == 1`: retorna `(x, x, 0)` — custo zero.
  - Se `n == 2`: **1** comparação para ordenar o par e retornar `(min, max, 1)`.
  - Caso geral: divide em duas metades `[0:mid]` e `[mid:]` e resolve recursivamente.
  - **Combina** com exatas **2 comparações**: uma para os mínimos e outra para os máximos.
  - Soma as comparações: `comp = compL + compR + 2`.

- `parse_numbers_from_cli(argv)`: parser simples para aceitar `"1 2 3"` ou `1 2 3`.

- `demo()`: executa alguns vetores para facilitar a validação manual.

---

## Relatório técnico

### 1) Contagem de operações (comparações)

Seja `T(n)` o total de comparações para um vetor de tamanho `n`, com bases:
- `T(1) = 0`,
- `T(2) = 1`.

Para `n ≥ 3`, dividimos em `⌊n/2⌋` e `⌈n/2⌉` elementos e gastamos **+2** comparações para combinar:
```
T(n) = T(⌊n/2⌋) + T(⌈n/2⌉) + 2
```
Para potências de 2 (`n=2^k`), a recorrência se simplifica para `T(n) = 2T(n/2) + 2` com `T(2)=1`.  
**Hipótese**: `T(n) = 3n/2 − 2`. Verificação por substituição:
```
T(n) = 2T(n/2) + 2
     = 2 * (3(n/2)/2 − 2) + 2
     = 2 * (3n/4 − 2) + 2
     = 3n/2 − 4 + 2
     = 3n/2 − 2  ✓
```
Para `n` arbitrário, pode‑se provar por indução forte que
```
T(n) = ⌈3n/2⌉ − 2,   para n ≥ 2.
```
**Conclusão**: o algoritmo realiza **≈ 1.5n comparações**, o que é **melhor** que a abordagem ingênua de testar cada elemento contra `min` e `max` (≈ `2n − 2`).

> Observação: a igualdade exata `⌈3n/2⌉ − 2` depende de tratar `n=2` como caso base com 1 comparação e realizar **apenas duas** comparações na etapa de combinação.

### 2) Teorema Mestre

Para a forma balanceada (`n` par), temos:
```
T(n) = 2 T(n/2) + Θ(1)
```
Identificação dos parâmetros:
- `a = 2`, `b = 2`, `f(n) = Θ(1)`
- `p = log_b a = log_2 2 = 1`

Como `f(n) = Θ(n^0) = O(n^{p−ε})` para `ε = 1`, aplica‑se o **Caso 1** do Teorema Mestre:
```
T(n) = Θ(n^p) = Θ(n)
```
Isto confirma que o tempo é **linear**, consistente com a contagem de comparações.

---

## Validação 

- Execute `python main.py` para ver vários casos (unitários, pares, ímpares, ordenado, reverso, misto).
- Compare o número de comparações observado `c` com `⌈3n/2⌉ − 2`.

Exemplo:
```py
arr = [3, 9, -5, 10, 7, 1, 2]
# n = 7
# limite teórico = ceil(3*7/2) - 2 = ceil(10.5) - 2 = 11 - 2 = 9
# o programa retorna c <= 9 (exato para essa divisão/combinação)
```

---

## Estrutura do repositório

```
maxmin-select-project/
├─ main.py
├─ README.md   ← este arquivo
└─ assets/
   └─ recursion_tree.png
```

---
