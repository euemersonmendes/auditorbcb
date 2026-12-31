# Guia de Bolso: SQL, DAX, Python & R — Auditor BCB 2026 (Perfil 3 | FGV)

Consulta ultrarrápida para revisão semanal e véspera de prova (Módulos **E1**, **E2** e **E5** — 22 questões objetivas + alta incidência na Discursiva).

---

## 1. SQL Avançado (FGV — Módulo E1)

### Ordem Lógica de Execução vs. Escrita
1. `FROM` / `JOIN` (define universo e aplica filtros do `ON`)
2. `WHERE` (filtra linhas antes de agrupar — **não aceita agregação nem alias do `SELECT`**)
3. `GROUP BY` (forma grupos)
4. `HAVING` (filtra grupos já agregados)
5. `SELECT` + **Window Functions** (`OVER(...)`)
6. `DISTINCT` → `ORDER BY` → `LIMIT / FETCH`

### Armadilhas Clássicas FGV em SQL
- **`LEFT JOIN` + filtro no `WHERE`:** Filtrar coluna da tabela da direita no `WHERE` (ex.: `WHERE b.status = 'ATIVO'`) elimina os `NULL`s gerados pelo `LEFT JOIN` e **converte a consulta em `INNER JOIN`**. O filtro deve ir na cláusula `ON`.
- **`RANK()` vs. `DENSE_RANK()` vs. `ROW_NUMBER()`:** Para valores `(100, 100, 90)`:
  - `ROW_NUMBER()` → `1, 2, 3` (sempre único)
  - `RANK()` → `1, 1, 3` (pula posição após empate)
  - `DENSE_RANK()` → `1, 1, 2` (**não** pula posição)
- **Window Frame padrão com `ORDER BY`:** `SUM(val) OVER (PARTITION BY conta ORDER BY dt)` usa por padrão `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW` (soma empatados juntos); para soma acumulada linha a linha estrita, use `ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`.
- **Consultas SARGable:** Aplicar função sobre coluna indexada (`WHERE YEAR(dt_op) = 2026`) **impede** uso de índice B-Tree (*Index Seek* vira *Full Scan*). Reescreva como intervalo: `WHERE dt_op >= '2026-01-01' AND dt_op < '2027-01-01'`.
- **`COUNT(*)` vs. `COUNT(col)`:** `COUNT(*)` conta linhas incluindo `NULL`; `COUNT(col)` ignora `NULL`.
- **`NOT IN` com `NULL`:** Se a subconsulta retornar qualquer `NULL`, `x NOT IN (subquery)` retorna **zero linhas** (lógica ternária). Prefira sempre `NOT EXISTS`.

---

## 2. DAX & Power BI (FGV — Módulo E5)

### Contextos Fundamentais
- **Contexto de Linha:** Avalia linha a linha (colunas calculadas e funções iteradoras terminadas em `X`: `SUMX`, `AVERAGEX`, `RANKX`). **Não** filtra tabelas relacionadas automaticamente.
- **Contexto de Filtro:** Conjunto de filtros ativos de segmentadores, visuais, linhas/colunas de matriz e `CALCULATE`. Propaga do lado **1 → N** (Dimensão → Fato).
- **`CALCULATE(<expr>, <filtro1>, ...)`:** Única função que altera o contexto de filtro **e** executa **Transição de Contexto** (converte contexto de linha em contexto de filtro equivalente quando chamada dentro de iterador ou coluna calculada).

### Padrões DAX que Caem na Prova
```dax
-- Participação percentual no total geral (ignora todos os filtros)
% Total = DIVIDE([Receita], CALCULATE([Receita], REMOVEFILTERS(dInstituicao)))

-- Acumulado no ano (exige Tabela Calendário marcada e contínua)
Saldo YTD = TOTALYTD([Saldo], dCalendario[Data])

-- Comparação com mesmo período do ano anterior
Saldo YoY % =
VAR Atual = [Saldo]
VAR Anterior = CALCULATE([Saldo], SAMEPERIODLASTYEAR(dCalendario[Data]))
RETURN DIVIDE(Atual - Anterior, Anterior)

-- RLS Dinâmica (Segurança em Nível de Linha)
[Email_Supervisor] = USERPRINCIPALNAME()
```
- **Regra de ouro:** Use `DIVIDE(a, b, 0)` em vez de `a / b` para evitar erro de divisão por zero / `Infinity`. Evite filtros bidirecionais e prefira **Star Schema** com relacionamento `1:*` unidirecional.

---

## 3. Python para Dados & Engenharia (FGV — Módulo E2)

### Pandas / NumPy Essencial
- **`loc` vs. `iloc`:** `df.loc['a':'c']` usa rótulos e **inclui** `'c'`; `df.iloc[0:3]` usa posições inteiras e **exclui** o índice `3`.
- **Vetorização vs. `iterrows()`:** Operações vetorizadas (`df['c'] = df['a'] * df['b']`, `np.where`, `np.select`) rodam em C compilado (10x–100x mais rápidas que loops Python).
- **Memória:** Converta strings repetidas para `category` (`df['uf'].astype('category')`), reduza `float64` → `float32` quando a precisão permitir, e leia arquivos gigantes em lotes (`chunksize=...`) ou com **Polars / DuckDB / PyArrow**.
- **Complexidade Big-O em Python:**
  - `x in dict` / `x in set`: **$O(1)$** médio (hash table)
  - `x in list`: **$O(n)$** linear
  - `list.sort()` / `sorted()` (Timsort): **$O(n \log n)$**
  - Geradores (`(x for x in ...)` / `yield`): avaliação preguiçosa (*lazy*), consumo **$O(1)$** de memória.

### Engenharia de Software & Git
- **SOLID:** `S` (Responsabilidade Única), `O` (Aberto/Fechado), `L` (Substituição de Liskov), `I` (Segregação de Interfaces), `D` (Inversão de Dependência — essencial para injetar *mocks* em `pytest`).
- **Git `merge` vs. `rebase`:** `merge` preserva histórico ramificado com *merge commit* (seguro em branches compartilhadas); `rebase` reescreve commits linearmente (**nunca** fazer `rebase` em `main` ou branch já enviada/compartilhada).

---

## 4. R para Estatística & Econometria (FGV — Módulos E2 & E4)

- **Pipeline `dplyr` (`tidyverse`):** `filter()` (linhas), `select()` (colunas), `mutate()` (novas variáveis), `group_by() |> summarise()` (agregação), `left_join()`.
- **Tratamento de `NA`:** `mean(c(1, 2, NA))` retorna **`NA`**! Sempre passe `na.rm = TRUE`.
- **Fórmulas em `lm()` / `glm()`:**
  - `y ~ x1 + x2`: aditivo (sem interação)
  - `y ~ x1 * x2`: equivalente a `x1 + x2 + x1:x2` (efeitos principais + interação)
  - `y ~ x1:x2`: **apenas** a interação
  - `y ~ . - id`: todas as variáveis exceto `id`
  - `glm(y ~ x1 + x2, family = binomial(link = "logit"), data = df)`: regressão logística.
