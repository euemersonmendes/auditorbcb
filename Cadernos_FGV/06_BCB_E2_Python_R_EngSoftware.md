# Caderno 06 — `06_BCB_E2_Python_R_EngSoftware`
## Módulo II (E2): Programação e Engenharia de Software Aplicada a Dados (6 questões na prova | Meta: 15q/semana)
**Filtro de referência:** Banca FGV | 2021–2026 | Nível Superior (CVM, TCU, CGU, SEFAZ, Câmara, Senado) + Cebraspe/Cesgranrio (R, Docker, K8s)  
**Formato:** 10 Questões Objetivas inéditas estilo FGV + 1 Questão Discursiva (até 30 linhas / 20 pontos)  
**Instrução:** Resolva todas antes de consultar o gabarito comentado ao final.

---

## Parte I — Questões Objetivas

### Questão 01 (Algoritmos, Estruturas de Dados e Complexidade)
Um script Python precisa verificar, para cada uma de $N$ transações financeiras, se o `cpf_destinatario` consta em uma lista restrita com $M$ registros. O analista compara armazenar a lista restrita em uma `list` Python (usando o operador `in`) versus em um `set` Python (baseado em tabela hash).

A complexidade temporal média da verificação de pertencimento (`x in estrutura`) para uma única consulta na `list` e no `set` é, respectivamente:

A) $O(M \log M)$ e $O(\log M)$.  
B) $O(M)$ e $O(1)$.  
C) $O(\log M)$ e $O(M^2)$.  
D) $O(1)$ em ambos os casos.  
E) $O(1)$ e $O(M)$.
---

### Questão 02 (Python — `pandas` e Indexação/Agregação)
Considere o seguinte trecho em Python usando `pandas`:
```python
import pandas as pd

df = pd.DataFrame({
    "banco": ["A", "A", "B", "B"],
    "valor": [100, 200, 50, None]
})
res = df.groupby("banco")["valor"].mean()
```
Qual será o resultado armazenado em `res["B"]` (por padrão, `skipna=True`)?

A) `50.0`, pois `pandas` ignora valores `NaN`/`None` por padrão no cálculo da média, dividindo a soma válida pela quantidade de elementos não nulos do grupo.  
B) `0.0`.  
C) Erro `TypeError`, pois `None` não pode coexistir com inteiros em uma `Series`.  
D) `25.0`, pois `None` é convertido automaticamente em zero antes do cálculo.  
E) `NaN`, pois qualquer valor ausente invalida a média do grupo.
---

### Questão 03 (Python — `scikit-learn` e Prevenção de Vazamento em Pipelines)
Um cientista de dados deseja padronizar variáveis numéricas com `StandardScaler` e treinar uma `LogisticRegression` usando validação cruzada de 5 dobras (`cross_val_score`) no `scikit-learn`.

Para evitar vazamento de dados (*data leakage*) entre treino e validação em cada dobra, a forma correta de implementar o fluxo é:

A) utilizar apenas `transform()` sem jamais executar `fit()`.  
B) chamar `scaler.fit_transform(X)` em todo o conjunto de dados antes de passar o resultado para `cross_val_score`.  
C) aplicar `scaler.fit(X_test)` no conjunto de teste e depois `transform(X_train)`.  
D) substituir o `Pipeline` por um laço manual que calcula média e desvio padrão sobre toda a tabela original.  
E) encapsular `StandardScaler()` e `LogisticRegression()` dentro de um `Pipeline` (ou `make_pipeline`) e passar esse `Pipeline` ao `cross_val_score`, garantindo que `fit` ocorra apenas nos dados de treino de cada dobra.
---

### Questão 04 (Python — `NumPy` e Vetorização)
Sobre operações com arrays `NumPy` em comparação a laços `for` puros em Python para cálculos numéricos em grandes matrizes:

A) laços `for` em Python são sempre mais rápidos que operações vetorizadas em `NumPy` devido ao interpretador CPython.  
B) `NumPy` não permite fatiamento (*slicing*) por visão (*view*), copiando sempre toda a matriz em memória.  
C) operações vetorizadas em `NumPy` delegam o processamento a rotinas compiladas em C/Fortran sobre blocos contíguos de memória (suportando *broadcasting*), oferecendo ganhos substanciais de desempenho e menor sobrecarga de interpretação.  
D) o conceito de *broadcasting* impede operações entre um vetor 1D e uma matriz 2D.  
E) um `ndarray` do `NumPy` armazena tipos heterogêneos arbitrários por padrão sem perda de eficiência de memória.
---

### Questão 05 (Programação em R — `tidyverse` / `dplyr`)
Considere o seguinte código em R utilizando o ecossistema `tidyverse`:
```r
library(dplyr)

resultado <- operacoes %>%
  filter(valor > 10000) %>%
  group_by(segmento) %>%
  summarise(
    qtd = n(),
    media_valor = mean(valor, na.rm = TRUE)
  ) %>%
  arrange(desc(media_valor))
```
Assinale a opção que descreve corretamente o que o código produz:

A) Remove a coluna `valor`, agrupa por `media_valor` e ordena de forma crescente.  
B) Filtra operações com valor superior a 10.000, agrupa por `segmento`, calcula a contagem de registros e a média de `valor` (ignorando `NA`s) por segmento, e ordena o resultado em ordem decrescente da média.  
C) Causa erro, pois o operador pipe (`%>%`) não permite encadear mais de duas funções.  
D) Cria uma nova coluna `media_valor` preservando todas as linhas originais sem agregação (comportamento de `mutate()`).  
E) Substitui todos os valores `NA` por 10.000 antes de filtrar.
---

### Questão 06 (Programação em R — `data.table`, `Shiny` e `tidymodels`)
No ecossistema R previsto no edital, a associação correta entre pacotes e suas finalidades principais é:

A) `dplyr` exclusivamente para redes neurais profundas; `tidyr` para controle de versão Git.  
B) `mlr3` para edição de planilhas Excel; `Shiny` para compilação de código C++.  
C) `data.table` para manipulação tabular de altíssimo desempenho em memória; `ggplot2` para visualização baseada na gramática de gráficos; `Shiny` para aplicações web/dashboards interativos; e `tidymodels` (ou `mlr3`/`caret`) para fluxos padronizados de modelagem e validação de ML.  
D) `ggplot2` para criação de APIs REST; `Shiny` para manipulação de bancos SQL; `survival` para séries temporais ARIMA.  
E) `forecast` para análise de sobrevivência; `purrr` para gráficos 3D; `readr` para deploy em Kubernetes.
---

### Questão 07 (Controle de Versão com Git)
Durante o desenvolvimento colaborativo de um pipeline em Git, uma analista precisa incorporar as alterações de sua branch `feature/validacao-sql` na branch `main` garantindo revisão por pares e histórico auditável no repositório corporativo.

Sobre o fluxo de trabalho com Git, assinale a alternativa correta:

A) O comando `git clone` cria uma nova branch local dentro de um repositório já existente sem baixar histórico.  
B) Executar `git push --force origin main` diretamente da máquina local é a prática recomendada para manter governança e revisão de código.  
C) O comando `git commit` envia automaticamente as alterações locais para o repositório remoto, dispensando `git push`.  
D) Abrir um *Pull Request* (ou *Merge Request*) a partir da branch de funcionalidade para `main`, submetendo o código a *code review* e execução automatizada de testes (CI) antes do *merge*, é a prática recomendada de engenharia de software.  
E) Conflitos de *merge* ocorrem apenas quando dois desenvolvedores trabalham em arquivos diferentes.
---

### Questão 08 (Testes de Software e Qualidade de Dados)
Uma equipe de engenharia de dados implementa testes automatizados antes de promover modelos e pipelines para produção. A diferença correta entre **teste unitário**, **teste de integração** e **teste de regressão** é:

A) teste de regressão é usado exclusivamente para avaliar modelos de regressão linear ($R^2$ e RMSE).  
B) testes de qualidade de dados substituem completamente testes unitários de código.  
C) testes automatizados não podem ser executados em pipelines de CI/CD.  
D) teste unitário verifica o comportamento isolado de uma menor unidade de código (ex.: função de cálculo de indicador); teste de integração valida a interação entre componentes/serviços (ex.: script + banco/API); e teste de regressão assegura que novas alterações não quebraram funcionalidades previamente validadas.  
E) teste unitário valida o sistema completo em produção; teste de integração testa apenas uma função isolada com *mocks*.
---

### Questão 09 (Reprodutibilidade, Ambientes Virtuais e Docker)
Um modelo de ciência de dados desenvolvido em um notebook local falhou ao ser implantado no servidor de produção devido a divergências entre versões de `pandas`, `scikit-learn` e bibliotecas do sistema operacional.

A combinação de práticas que resolve estruturalmente esse problema de reprodutibilidade é:

A) fixar versões exatas de dependências (*lockfile* / `requirements.txt` ou `pyproject.toml`), separar código de produção em módulos/scripts testáveis, fixar sementes aleatórias (*random seeds*) e empacotar a aplicação com suas dependências de runtime em uma imagem **Docker**.  
B) converter todo o código Python em macros de planilha eletrônica.  
C) copiar manualmente o notebook `.ipynb` por pen drive e instalar sempre a versão `latest` de cada biblioteca em produção.  
D) desativar ambientes virtuais e instalar todas as bibliotecas no Python global do sistema operacional.  
E) remover o controle de versão Git para evitar conflitos entre ambientes.
---

### Questão 10 (Orquestração com Kubernetes e CI/CD)
Sobre **Docker** e **Kubernetes** aplicados a cargas de trabalho analíticas e microsserviços de inferência de IA:

A) Pipelines de CI/CD só se aplicam a desenvolvimento front-end, não sendo compatíveis com modelos de dados ou APIs Python.  
B) Docker é uma máquina virtual completa que emula hardware e executa um kernel completo separado para cada contêiner.  
C) Contêineres Docker garantem automaticamente conformidade com a LGPD sem controle de acesso.  
D) Kubernetes substitui completamente a necessidade de imagens de contêineres.  
E) Contêineres compartilham o kernel do sistema operacional hospedeiro oferecendo isolamento leve e portabilidade, enquanto o **Kubernetes** atua como orquestrador responsável por agendamento, autorrecuperação (*self-healing*), escalonamento automático (*autoscaling*) e atualizações contínuas (*rolling updates*) de contêineres em cluster.
---

## Parte II — Questão Discursiva (Até 30 linhas | 20 pontos)

**Enunciado:**  
Uma equipe de Ciência de Dados do BCB desenvolveu um protótipo de detecção de anomalias em Python dentro de um único notebook exploratório (`.ipynb`), sem controle de versão padronizado, sem testes automatizados e com dependências instaladas manualmente na máquina do analista. A área de TI precisa promover essa solução para produção com confiabilidade e auditabilidade.

Redija um plano técnico objetivo abordando:
1. **Refatoração e boas práticas de engenharia (7 pontos):** explique como transformar o notebook em código modularizado, testável e versionado com Git (branches, *pull requests*, *code review* e testes unitários/integração/qualidade de dados).
2. **Reprodutibilidade e empacotamento (7 pontos):** detalhe o papel do gerenciamento de dependências, fixação de sementes, contêineres **Docker** e orquestração em **Kubernetes** para garantir comportamento idêntico entre desenvolvimento, homologação e produção.
3. **Automação via CI/CD (6 pontos):** descreva as etapas essenciais de um pipeline de Integração e Entrega Contínuas (CI/CD) para validar código, segurança e qualidade antes do deploy automatizado.

---

## Parte III — Gabarito Comentado e Espelho da Discursiva

| Questão | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Resposta** | **B** | **A** | **E** | **C** | **B** | **C** | **D** | **D** | **A** | **E** |

- **01 — B:** Busca linear em `list` é $O(M)$; busca em tabela hash (`set`/`dict`) é $O(1)$ no caso médio.
- **02 — A:** No `pandas`, `mean()` usa `skipna=True` por padrão: para o grupo `"B"`, apenas `50` é válido → média `50.0`.
- **03 — E:** O `Pipeline` garante que o `StandardScaler` faça `fit` apenas na dobra de treino e `transform` na dobra de validação, impedindo *data leakage*.
- **04 — C:** Vetorização em C/Fortran + memória contígua + *broadcasting* explicam a performance do `NumPy`.
- **05 — B:** `filter` → `group_by` → `summarise` (agrega em 1 linha por segmento) → `arrange(desc(...))`.
- **06 — C:** Mapeamento exato dos pacotes de R cobrados explicitamente no item 2 do Anexo I.
- **07 — D:** Fluxo padrão corporativo: branch dedicada → PR/MR → *code review* + CI → *merge*.
- **08 — D:** Definição clássica de unitário, integração e regressão (pegadinha FGV na A confundindo teste de regressão com regressão linear).
- **09 — A:** Pinning de dependências + modularização + *seeds* + Docker garantem reprodutibilidade de ponta a ponta.
- **10 — E:** Contêineres compartilham o kernel do host (não são VMs completas); Kubernetes faz orquestração, *self-healing*, *autoscaling* e *rolling updates*.

### Espelho da Discursiva (20 pontos)
- **Item 1 (7 pts):** Extração da lógica do notebook para módulos/scripts Python estruturados (separando ingestão, pré-processamento, treino e inferência) (2,5 pts); fluxo Git com branches, PRs e *code review* (2,0 pts); testes unitários, de integração e de qualidade de dados/esquema (2,5 pts).
- **Item 2 (7 pts):** Fixação de versões de dependências (*lockfile*) e *random seeds* (2,5 pts); empacotamento em imagem Docker imutável (2,5 pts); orquestração com Kubernetes (escalabilidade, *health checks*, *self-healing* e *rolling updates*) (2,0 pts).
- **Item 3 (6 pts):** Etapas do pipeline CI/CD: *linting*/formatação, execução automática de testes, varredura de vulnerabilidades/segredos em código e imagem Docker, build/publicação em registry e deploy controlado (homologação → produção com possibilidade de *rollback*) (6 pts).
