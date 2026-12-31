# Guia Teórico 03 — E2: Programação e Engenharia de Software Aplicada a Dados
**Peso na Prova:** 6 questões (6,7% da Objetiva) + Base de código/MLOps  
**Tópicos Cobertos:** E2.01 a E2.06 do Edital Verticalizado

---

## 1. Algoritmos, Estruturas de Dados e Complexidade (E2.01)

| Estrutura / Algoritmo | Busca Média | Busca Pior Caso | Inserção / Remoção Média | Observação de Prova |
| :--- | :---: | :---: | :---: | :--- |
| **Array / `list` (Python)** | $O(n)$ | $O(n)$ | Fim: $O(1)$ amort.; Início/Meio: $O(n)$ | Acesso por índice `arr[i]` é $O(1)$; `x in lista` é linear! |
| **Tabela Hash (`dict`, `set`)** | **$O(1)$** | $O(n)$ | **$O(1)$** | Colisões tratadas por encadeamento ou endereçamento aberto; chaves devem ser imutáveis/*hashable* |
| **Árvore Binária Balanceada (AVL/RB)** | $O(\log n)$ | $O(\log n)$ | $O(\log n)$ | Mantém elementos ordenados (diferente de hash) |
| **Busca Binária** | $O(\log n)$ | $O(\log n)$ | — | Exige estrutura **previamente ordenada** e acesso aleatório |
| **Pilha (*Stack*) / Fila (*Queue*)** | $O(n)$ | $O(n)$ | **$O(1)$** | Pilha = **LIFO** (chamadas/recursão); Fila = **FIFO** (mensageria/BFS) |
| **Merge Sort / Timsort** | — | $O(n \log n)$ | — | **Estável**; Python usa **Timsort** ($O(n \log n)$ pior caso, $O(n)$ quase ordenado) |
| **Quick Sort** | — | $O(n^2)$ | — | Médio **$O(n \log n)$**, *in-place*, **não estável** |

- **Hierarquia Big-O (do mais rápido ao mais lento):** $O(1) < O(\log n) < O(n) < O(n \log n) < O(n^2) < O(2^n) < O(n!)$.

---

## 2. Paradigmas: OO e Programação Funcional (E2.02)
- **Orientação a Objetos (OO):**
  - *Encapsulamento:* ocultar estado interno expondo interface controlada.
  - *Herança:* relação "é um" (`class Supervisao(Auditoria)` — cuidado com herança profunda; prefira composição).
  - *Polimorfismo:* objetos de classes distintas respondem à mesma interface/método de formas específicas.
  - *Abstração:* classes/interfaces abstratas definindo contratos sem implementação concreta.
- **Programação Funcional (muito usada em pipelines Spark/Python/R):**
  - *Funções puras:* mesma entrada sempre gera mesma saída, sem efeitos colaterais (*side effects*).
  - *Imutabilidade:* dados não são alterados no lugar; transformações produzem novos objetos (essencial para paralelismo seguro!).
  - *Funções de ordem superior:* recebem ou retornam funções (`map`, `filter`, `reduce`, `purrr::map`).

---

## 3. Python para Ciência de Dados (E2.03)

### 3.1 `NumPy` e Vetorização
- `ndarray`: homogêneo em tipo (`dtype`), armazenado em bloco contíguo de memória; operações vetorizadas executam em C evitando laços do CPython.
- **Broadcasting:** permite operar arrays de dimensões compatíveis (ex.: matriz $(100, 5)$ menos vetor $(5,)$).
- **View vs. Copy:** fatiamento (`a[1:4]`) retorna *view* (compartilha memória); *fancy indexing* (`a[[0, 2]]`) ou filtro booleano (`a[a > 0]`) retorna *copy*.

### 3.2 `pandas` — Pegadinhas FGV de Código
- **`loc` vs. `iloc`:**
  - `df.loc[1:3]` usa **rótulos** e o limite superior `3` é **inclusivo**!
  - `df.iloc[1:3]` usa **posições inteiras** e o limite superior `3` é **exclusivo** (retorna índices 1 e 2)!
- **Tratamento de `NaN`/`None`:**
  - `df.groupby("banco")["valor"].mean()` usa `skipna=True` por padrão (divide apenas pela quantidade de não nulos!).
  - `NaN == NaN` avalia para **`False`**! Use `.isna()` ou `.notna()`.
- **`SettingWithCopyWarning`:** evite indexação encadeada `df[df.a > 0]['b'] = 1`; use `df.loc[df['a'] > 0, 'b'] = 1`.
- **`merge()`:** equivale ao SQL `JOIN` (`how='inner'|'left'|'right'|'outer'`, `validate='many_to_one'` evita explosão silenciosa de linhas!).

### 3.3 `SciPy`, `statsmodels`, `scikit-learn` e APIs
- **`SciPy`:** `scipy.stats` (distribuições, testes `ttest_ind`, `mannwhitneyu`, `chi2_contingency`), `scipy.optimize` (otimização/LP `linprog`).
- **`statsmodels`:** foco estatístico/econométrico (tabela OLS com p-valores, VIF, testes de heterocedasticidade, `ARIMA`/`SARIMAX`, `Logit`). **Pegadinha:** `statsmodels.OLS(y, X)` **não** adiciona intercepto automaticamente — exige `sm.add_constant(X)`!
- **`scikit-learn`:** foco preditivo (`fit/predict/transform`). Sempre encapsular transformadores em `Pipeline` / `ColumnTransformer` dentro do `cross_val_score` ou `GridSearchCV` para evitar **data leakage**!
- **Consumo de APIs (`requests` / `httpx`):** sempre definir `timeout`, tratar `response.raise_for_status()` (`try/except`), usar paginação e sessão reutilizável.

---

## 4. Programação em R (E2.04 — Cobrança Explícita no Edital!)

A FGV/Cebraspe frequentemente cobra leitura de código em R e correspondência exata de pacotes:

### 4.1 `tidyverse` & `data.table`
- **Operador pipe:** `%>%` (magrittr) ou `|>` (R nativo 4.1+).
- **`dplyr` (verbos principais):**
  - `filter()` (linhas) | `select()` (colunas) | `mutate()` (cria/altera colunas mantendo linhas) | `arrange(desc(x))` (ordena) | `group_by() %>% summarise()` (agrega colapsando linhas).
  - *Atenção:* em `mean(x)`, se houver um único `NA`, o R retorna **`NA`** por padrão (diferente do `pandas`!). É obrigatório passar **`na.rm = TRUE`**!
- **`tidyr`:** `pivot_longer()` (colunas → linhas, formato longo) e `pivot_wider()` (linhas → colunas, formato largo); `drop_na()`, `replace_na()`.
- **`readr`:** leitura rápida de arquivos planos (`read_csv()`, `read_delim()`).
- **`purrr`:** programação funcional (`map()`, `map_dbl()`, `map_df()` — substitui laços `for` e família `*apply`).
- **`data.table`:** altíssima performance em memória com sintaxe concisa **`DT[i, j, by]`**:
  - `i` = filtro/ordenação de linhas; `j` = seleção/cálculo/atualização in-place (`:=`); `by` = agrupamento.
  - Ex.: `dt[valor > 1000, .(media = mean(valor)), by = segmento]`.

### 4.2 Visualização, Apps e Modelagem em R

| Pacote R | Finalidade Principal (Memorizar!) |
| :--- | :--- |
| **`ggplot2`** | Visualização baseada na **Gramática dos Gráficos**: camadas somadas com **`+`** (`ggplot(df, aes(x, y)) + geom_point() + facet_wrap(~uf)`). |
| **`Shiny`** | Aplicações web e dashboards interativos com arquitetura reativa: **`ui`** (interface) + **`server`** (lógica `reactive()`, `renderPlot()`) + `shinyApp(ui, server)`. |
| **`caret`** | Framework clássico unificado para treino/validação de ML (`train()`, `trainControl()`). |
| **`tidymodels`** | Sucessor moderno do `caret` no estilo tidyverse (`rsample` split, `recipes` pré-processamento sem leakage, `parsnip` modelos, `workflows`, `yardstick` métricas). |
| **`mlr3`** | Framework orientado a objetos (R6) de ML avançado, pipelines em grafos e tuning em larga escala. |
| **`forecast`** | Séries temporais (`auto.arima()`, `ets()`, `forecast()` — ecossistema clássico de Rob Hyndman). |
| **`survival`** | Análise de sobrevivência (`Surv(tempo, status)`, `survfit()` para Kaplan-Meier, `coxph()` para modelo de Cox). |

---

## 5. Git, Testes, Reprodutibilidade, CI/CD, Docker e Kubernetes (E2.05–E2.06)

### 5.1 Controle de Versão com Git
- **Ciclo:** `Working Directory` → `git add` → `Staging Area` → `git commit` (repositório local) → `git push` (remoto).
- **Branches & Pull Requests:** `git checkout -b feature/x` (ou `git switch -c`); nunca commitar direto na `main`; abrir **Pull Request (PR)** para *code review* + execução automática de testes (CI).
- **`merge` vs. `rebase`:** `merge` preserva a bifurcação real criando um *merge commit*; `rebase` reescreve os commits no topo da branch destino gerando histórico linear (**nunca** fazer `rebase` ou `push --force` em branch compartilhada como `main`!).
- **Conflito de merge:** ocorre quando duas branches modificam as **mesmas linhas** do mesmo arquivo (ou uma deleta o que a outra editou); resolve-se editando os marcadores `<<<<<<<`, `=======`, `>>>>>>>`, dando `git add` e `git commit`.

### 5.2 Testes e Reprodutibilidade
- **Pirâmide de Testes:**
  - *Unitário:* testa função/unidade isolada (rápido, usa *mocks* para banco/API).
  - *Integração:* testa interação real entre módulos (ex.: script Python + Postgres/API).
  - *Regressão:* verifica se mudança nova não quebrou comportamento já validado (não confundir com regressão estatística!).
  - *Qualidade de dados:* valida esquema, nulos, faixas e distribuições no pipeline (*Great Expectations / Pandera / dbt tests*).
- **Reprodutibilidade:** ambientes virtuais (`venv`, `conda`), fixação exata de versões (*lockfile* `requirements.txt` / `poetry.lock` / `renv.lock`), fixação de `random_seed`, separação entre notebooks exploratórios e módulos Python testáveis.

### 5.3 CI/CD, Docker e Kubernetes
- **CI (Integração Contínua):** a cada *push*/PR, executa *linting* (`ruff`/`flake8`), testes unitários/integração, análise estática de segurança/segredos e *build* automático.
- **CD (Entrega/Implantação Contínua):** empacota artefato/imagem, promove para homologação e produção com estratégia segura (*canary*, *blue-green*, *rollback* fácil).
- **Docker (Contêiner) vs. VM:**
  - *VM:* virtualiza hardware e roda um **SO/kernel completo** por instância (pesada).
  - *Contêiner Docker:* **compartilha o kernel do SO hospedeiro**, isolando processos/bibliotecas via *namespaces* e *cgroups* (leve, rápido, imutável a partir de um `Dockerfile` → Imagem → Contêiner).
- **Kubernetes (K8s):** orquestrador de contêineres em cluster:
  - *Pod:* menor unidade implantável (1 ou mais contêineres compartilhando rede/volume).
  - *Deployment / ReplicaSet:* mantém número desejado de réplicas e faz *rolling updates* / *rollbacks*.
  - *Service / Ingress:* descoberta de serviço e roteamento de tráfego.
  - Recursos-chave: **agendamento**, **autorrecuperação (*self-healing*)** e **escalonamento automático (HPA)**.
