# Caderno Inédito FGV 04 — Defaults de Python/R & Questões Espelho (CVM 2024 / ALEGO 2026 / DATAPREV 2026)

**Foco:** Auditor do Banco Central do Brasil — Edital nº 01/2026 (Perfil 3 – Inteligência de Dados | Banca FGV)
**Estrutura:** Checklist de Defaults de APIs Python/R + **10 Questões Inéditas (padrão FGV 2024–2026, gabarito equilibrado 2A/2B/2C/2D/2E)** + Gabarito Comentado + **1 Questão Discursiva (30 linhas / 20 pts)** calibrada contra descontos de Seleção Vocabular.

---

## Parte 1 — Checklist Rápido de Defaults & Armadilhas de APIs (FGV 2024–2026)

| Biblioteca | Método / Classe | Comportamento Padrão Real (Default) | Armadilha Clássica da FGV |
|---|---|---|---|
| **TensorFlow / Keras 3** | `keras.layers.Dense(units)` | `activation=None` → **função linear** ($f(x)=x$) | Achar que o padrão é `ReLU` ou `sigmoid`. |
| **TensorFlow / Keras 3** | `keras.layers.Conv2D(...)` | `padding='valid'` (sem padding; reduz dimensão espacial) | Confundir `'valid'` com `'same'`. |
| **PyTorch** | `nn.CrossEntropyLoss()` | Aplica `LogSoftmax` + `NLLLoss` **internamente** (recebe *logits* brutos) | Passar saída já com `Softmax` para `CrossEntropyLoss`. |
| **PyTorch** | `nn.Dropout(p=0.5)` | Ativo em `model.train()`; **desligado** em `model.eval()` | Esquecer `model.eval()` na inferência e gerar predições estocásticas. |
| **pandas vs. NumPy** | `df['x'].std()` vs. `np.std(arr)` | `pandas` usa **`ddof=1`** (amostral, $n-1$); `NumPy` usa **`ddof=0`** (populacional, $n$) | Assumir que ambos retornam o mesmo desvio-padrão. |
| **pandas** | `df.dropna()` | `axis=0`, `how='any'`, `inplace=False` (retorna novo DataFrame) | Achar que modifica `df` no lugar sem `inplace=True`. |
| **pandas** | `df.groupby('k')['x'].mean()` | Ignora `NaN` por padrão (`skipna=True`) | Em **R**, `mean(x)` com `NA` retorna **`NA`** se não passar `na.rm = TRUE`! |
| **pandas** | `pd.merge(a, b, on='id')` | `how='inner'` por padrão | Confundir com `left` join. |
| **scikit-learn** | `clf.predict(X)` | Retorna um `numpy.ndarray` 1D (ex.: `[1]`, e em `IsolationForest`: **`-1` = anomalia**, **`1` = normal**) | Confundir convenção de rótulo ou formato de array `[1]`. |
| **scikit-learn** | `LogisticRegression()` | Regularização **L2** ativada por padrão (`C=1.0`, onde menor `C` = maior regularização) | Achar que não regulariza por padrão ou inverter o efeito de `C`. |
| **NLTK** | `word_tokenize` + `stopwords` | `stopwords.words('portuguese')` está todo em **minúsculas** (*case-sensitive*); `word_tokenize` mantém pontuação (`'!'`, `'.'`) | Esquecer `.lower()` antes de filtrar *stop words* (deixa `"Eu"`, `"A"`). |
| **spaCy** | `token.pos_` vs. `token.dep_` | `pos_` = classe gramatical (*Part-of-Speech*); `dep_` = dependência sintática | Trocar `pos_` (morfologia) por `dep_` (sintaxe) ou `lemma_` (lema). |

---

## Parte 2 — 10 Questões Inéditas Estilo FGV (Espelho CVM 2024 / ALEGO 2026 / DATAPREV 2026)

### Questão 01 — Deep Learning (Keras / PyTorch — Módulo E6 | Nível Difícil)
Um auditor de Inteligência de Dados do Banco Central desenvolve uma rede neural multicamadas em Python 3.11 com Keras 3.0 para prever o *spread* contínuo de operações de crédito (problema de regressão). Na camada de saída do modelo, o auditor escreve exatamente a instrução:

```python
saida = keras.layers.Dense(units=1)(camada_oculta)
```

Considerando a documentação oficial do Keras 3.0 / TensorFlow e as boas práticas de treinamento em PyTorch, assinale a alternativa correta:
- **A)** Como o parâmetro `activation` não foi especificado (`None`), a camada `Dense` aplica por padrão a função de ativação linear ($f(x) = x$), comportamento adequado para a camada de saída em tarefas de regressão contínua sem restrição de intervalo.
- **B)** Quando `activation` é omitido em `keras.layers.Dense`, a biblioteca aplica automaticamente a função `ReLU`, impedindo que a camada de saída gere previsões negativas.
- **C)** Em PyTorch, ao utilizar `nn.CrossEntropyLoss()` em um problema paralelo de classificação multiclasse, é obrigatório aplicar `nn.Softmax(dim=-1)` na última camada antes de passar o tensor para a função de perda, sob pena de divergência numérica.
- **D)** Em `keras.layers.Dense(units=1)`, a omissão de `activation` força o uso da função `sigmoid`, restringindo a saída ao intervalo aberto $(0, 1)$.
- **E)** A ausência do parâmetro `activation` gera exceção `ValueError` em tempo de compilação do modelo (`model.compile`), exigindo declaração explícita de `'linear'`.

---

### Questão 02 — Python para Dados: pandas vs. NumPy (Módulo E2 | Nível Difícil)
Durante a auditoria de uma carteira de títulos públicos, um analista executou o seguinte código em Python 3.11 (NumPy 1.26 / pandas 2.2) sobre uma série de retornos diários sem valores ausentes:

```python
import numpy as np
import pandas as pd

valores = [2.0, 4.0, 4.0, 4.0, 5.0, 5.0, 7.0, 9.0]
s = pd.Series(valores)
arr = np.array(valores)

d_pandas = s.std()
d_numpy = np.std(arr)
```

Ao comparar `d_pandas` e `d_numpy`, o analista observou que os valores diferiam ligeiramente. A explicação técnica correta para essa diferença é:
- **A)** `pd.Series.std()` remove automaticamente os extremos superior e inferior (média aparada) antes do cálculo, enquanto `np.std()` considera todos os elementos.
- **B)** `np.std()` calcula o desvio-padrão amostral dividindo por $n - 1$ (`ddof=1`), ao passo que `pd.Series.std()` calcula o desvio-padrão populacional dividindo por $n$ (`ddof=0`).
- **C)** `pd.Series.std()` utiliza por padrão `ddof=1` (estimador amostral com denominador $n - 1$, retornando aproximadamente $2{,}138$), enquanto `np.std()` utiliza por padrão `ddof=0` (denominador $n$, retornando exatamente $2{,}0$).
- **D)** A diferença decorre exclusivamente de arredondamento em ponto flutuante (`float32` no NumPy contra `float64` no pandas).
- **E)** Ambos os métodos utilizam `ddof=1` por padrão, mas `pd.Series.std()` aplica correção logarítmica sobre séries financeiras.

---

### Questão 03 — NLP e Pré-processamento em Python (NLTK — Módulo E6 | Nível Difícil)
Considere o seguinte trecho em Python 3.11 com NLTK 3.8.1 utilizado na análise exploratória de reclamações de clientes bancários:

```python
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords

texto = "Eu não recebi o estorno!"
sw = set(stopwords.words("portuguese"))
tokens = word_tokenize(texto, language="portuguese")
resultado = [t for t in tokens if t not in sw]
```

Assumindo que `"eu"`, `"não"` e `"o"` constam na lista padrão de `stopwords.words("portuguese")` em letras minúsculas, o valor exato da lista `resultado` e o risco semântico envolvido em pipelines de NLP são:
- **A)** `['recebi', 'estorno']`, pois `stopwords.words("portuguese")` realiza correspondência insensível a maiúsculas/minúsculas e remove pontuação automaticamente.
- **B)** `['Eu', 'não', 'recebi', 'estorno']`, pois a palavra `"não"` nunca integra listas de *stop words* em português.
- **C)** `['recebi', 'estorno', '!']`, pois `word_tokenize` converte todos os tokens para minúsculas antes de retornar a lista.
- **D)** `['Eu', 'recebi', 'estorno']`, pois `word_tokenize` descarta sinais de pontuação como `'!'`, mantendo apenas palavras alfanuméricas.
- **E)** `['Eu', 'recebi', 'estorno', '!']`, pois a comparação `t not in sw` é sensível a maiúsculas/minúsculas (mantendo `"Eu"`), `word_tokenize` preserva `'!'` como token separado, e a remoção indiscriminada de `"não"` inverte a polaridade da frase em tarefas de análise de sentimento ou Transformers.

---

### Questão 04 — Detecção de Anomalias & scikit-learn (Módulo E6 | Nível Padrão FGV)
A equipe de segurança cibernética do Banco Central precisa identificar transações anômalas e isoladas em um fluxo multidimensional de tráfego de rede do Sistema de Pagamentos Brasileiro, onde não há rótulos prévios de ataque e o volume de dados é elevado. O analista decide implementar `IsolationForest` da biblioteca `scikit-learn 1.7`. Sobre o algoritmo e o comportamento de sua API, assinale a alternativa correta:
- **A)** O `IsolationForest` exige base previamente rotulada (aprendizado supervisionado) e retorna `1` para anomalias e `0` para observações normais no método `predict(X)`.
- **B)** O `IsolationForest` isola anomalias por meio de particionamentos aleatórios em árvores (anomalias exigem caminhos médios mais curtos da raiz até a folha) e seu método `predict(X)` retorna um `ndarray` contendo `-1` para anomalias e `1` para observações normais (*inliers*).
- **C)** O método `DBSCAN` é sempre superior ao `IsolationForest` em espaços de altíssima dimensionalidade por não sofrer com a maldição da dimensionalidade em distâncias euclidianas.
- **D)** O `IsolationForest` identifica outliers calculando exclusivamente o intervalo interquartil ($IQR = Q_3 - Q_1$) de cada variável de forma univariada e independente.
- **E)** O parâmetro `contamination` no `IsolationForest` define o número mínimo de árvores na floresta, não interferindo no limiar de decisão de `predict(X)`.

---

### Questão 05 — Leitura de Código PyTorch: Treino vs. Inferência (Módulo E6 | Nível Difícil)
Um cientista de dados do BCB definiu a seguinte rede neural em PyTorch para classificação de risco de liquidez em 3 classes:

```python
import torch.nn as nn

class BCBNet(nn.Module):
    def __init__(self, d_in):
        super().__init__()
        self.fc1 = nn.Linear(d_in, 64)
        self.act = nn.Tanh()
        self.drop = nn.Dropout(p=0.2)
        self.fc2 = nn.Linear(64, 3)

    def forward(self, x):
        return self.fc2(self.drop(self.act(self.fc1(x))))
```

Ao colocar o modelo em produção para pontuar instituições financeiras, o auditor executou `modelo(X_novo)` **sem** chamar previamente `modelo.eval()` e percebeu que duas execuções consecutivas sobre a mesma entrada `X_novo` produziram pontuações diferentes. A causa exata e a correção adequada são:
- **A)** A função `nn.Tanh()` gera ruído gaussiano aleatório em tempo de inferência; deve-se substituí-la por `nn.ReLU()`.
- **B)** A camada `nn.Linear` reinicializa seus pesos aleatoriamente a cada chamada de `forward()`; deve-se congelar os pesos com `requires_grad=True`.
- **C)** A ausência de `nn.Softmax` na saída provoca comportamento não determinístico na multiplicação matricial da camada `fc2`.
- **D)** Sem `modelo.eval()`, a camada `nn.Dropout(p=0.2)` permanece em modo de treinamento, zerando aleatoriamente 20% das ativações a cada inferência; deve-se chamar `modelo.eval()` e envolver a inferência em `with torch.no_grad():`.
- **E)** O erro ocorre porque `nn.Dropout` só pode ser utilizado após a última camada linear (`fc2`), nunca entre camadas ocultas.

---

### Questão 06 — Equivalência R (`tidyverse`) vs. Python (`pandas`) e Valores Ausentes (Módulo E2 | Nível Difícil)
Um auditor recebeu a tarefa de migrar um script estatístico de **R (`dplyr`)** para **Python (`pandas`)** sobre uma tabela `df` contendo colunas `segmento` e `inadimplencia` (esta última com diversos valores ausentes `NA`/`NaN`). Compare os dois trechos abaixo:

```r
# Código em R (dplyr)
df |> group_by(segmento) |> summarise(media = mean(inadimplencia))
```

```python
# Código em Python (pandas)
df.groupby("segmento")["inadimplencia"].mean()
```

Assinale a alternativa correta sobre a equivalência entre os dois códigos:
- **A)** Embora `dplyr::group_by() + summarise()` seja o equivalente conceitual de `pandas.groupby() + agregação`, os resultados diferirão em qualquer segmento que contenha ao menos um valor ausente: o código em R retornará `NA` (pois `mean()` tem `na.rm = FALSE` por padrão), enquanto o `pandas` ignorará os `NaN` (`skipna=True`) e calculará a média dos valores válidos.
- **B)** Ambos os códigos produzem resultados numéricos idênticos em todos os cenários, pois tanto `mean()` no R quanto `.mean()` no pandas descartam valores ausentes por padrão.
- **C)** O código em `pandas` retornará `NaN` para qualquer segmento com valor ausente, enquanto o código em R ignorará automaticamente os `NA`.
- **D)** O código em R lançará erro de sintaxe porque o operador pipe nativo `|>` não é aceito pelas funções do pacote `dplyr`.
- **E)** O código em `pandas` agrupa corretamente, mas retorna a soma em vez da média quando encontra valores `NaN`.

---

### Questão 07 — Econometria & Séries Temporais: Cointegração de Engle-Granger (Módulo E4 | Nível Difícil)
Um economista-auditor do BCB analisa duas séries macroeconômicas integradas de ordem 1, $Y_t \sim I(1)$ e $X_t \sim I(1)$, para verificar se há relação de equilíbrio de longo prazo entre crédito bancário e PIB. Ele estima a regressão por MQO ($Y_t = \alpha + \beta X_t + \hat{u}_t$) e aplica o teste Augmented Dickey-Fuller (ADF) sobre os resíduos estimados $\hat{u}_t$, obtendo **p-valor igual a 0,42** (com nível de significância $\alpha = 0{,}05$). A conclusão econométrica correta é:
- **A)** Rejeita-se a hipótese nula de raiz unitária nos resíduos; logo, os resíduos são estacionários $I(0)$ e as séries $Y_t$ e $X_t$ são cointegradas.
- **B)** Como o p-valor é superior a 0,05, comprova-se que os resíduos são estacionários e que os coeficientes estimados por MQO em nível são superconsistentes.
- **C)** Não se rejeita a hipótese nula de raiz unitária nos resíduos ($\hat{u}_t$ permanece não estacionário); portanto, não há evidência de cointegração entre $Y_t$ e $X_t$, caracterizando risco de regressão espúria se estimadas em nível.
- **D)** O teste ADF sobre resíduos tem como hipótese nula a estacionariedade da série; logo, o p-valor de 0,42 confirma que a relação é causal e livre de espúria.
- **E)** Duas séries $I(1)$ nunca podem ser cointegradas, independentemente do resultado do teste ADF sobre os resíduos.

---

### Questão 08 — Big Data: Hadoop MapReduce vs. Apache Spark (Módulo E3 | Nível Padrão FGV — Estilo DATAPREV 2026)
Sobre o processamento distribuído de grandes volumes de dados financeiros em Hadoop MapReduce e Apache Spark, analise as afirmativas a seguir e classifique-as como **Verdadeiras (V)** ou **Falsas (F)**:

- **( ) I.** Enquanto o Hadoop MapReduce persiste resultados intermediários em disco entre etapas de *map* e *reduce*, o Apache Spark prioriza o processamento em memória RAM, reduzindo significativamente a latência em algoritmos iterativos de *Machine Learning*.
- **( ) II.** No Apache Spark, transformações como `filter()` e `map()` são executadas imediatamente de forma ávida (*eager evaluation*), enquanto ações como `count()` e `collect()` são preguiçosas (*lazy evaluation*) e apenas constroem o grafo DAG.
- **( ) III.** Para tolerância a falhas, o HDFS baseia-se primordialmente na replicação de blocos entre nós do cluster, enquanto os RDDs do Spark utilizam o registro de linhagem (*RDD lineage*) para recomputar partições perdidas a partir das transformações originais.

Assinale a alternativa que apresenta a sequência correta, de cima para baixo:
- **A)** V – V – V.
- **B)** F – V – F.
- **C)** V – V – F.
- **D)** F – F – V.
- **E)** V – F – V.

---

### Questão 09 — Privacidade, LGPD e Ataques de Reidentificação (Módulo E7 | Nível Difícil — Estilo CVM 2024)
Antes de compartilhar uma base microdados de operações financeiras com pesquisadores externos, uma instituição removeu nomes e CPFs dos clientes, substituindo-os por códigos numéricos sequenciais (`ID_0001`, `ID_0002`, ...) cuja tabela de correspondência ficou arquivada internamente. Apesar disso, um auditor alertou que cruzamentos estatísticos dessa base com conjuntos de dados públicos externos ainda permitiriam inferir se um indivíduo específico participou da base. À luz da LGPD e das técnicas de privacidade de dados, assinale a alternativa correta:
- **A)** A substituição de nomes e CPFs por códigos sequenciais configura anonimização irreversível, retirando a base do escopo da LGPD.
- **B)** O procedimento descrito configura **pseudonimização** (mantendo os dados sob o regime da LGPD), e a técnica matematicamente projetada para limitar o risco de reidentificação ou inferência de pertinência mesmo diante de ataques de vinculação com bases externas é a **privacidade diferencial** (injeção calibrada de ruído estatístico).
- **C)** O *k-anonymity* garante proteção absoluta contra qualquer ataque de vinculação com informações auxiliares externas, dispensando a privacidade diferencial.
- **D)** A assinatura digital sobre o arquivo CSV impede matematicamente a reidentificação dos titulares ao conferir confidencialidade aos registros.
- **E)** No setor público, o compartilhamento de dados pessoais com pesquisadores dispensa observância aos princípios da finalidade e necessidade previstos na LGPD.

---

### Questão 10 — OLAP Clássico & Arquitetura Power BI (Módulo E1 / E5 | Nível Padrão FGV — Estilo CVM 2024 / ALEGO 2026)
No portal analítico de supervisão do Banco Central, um auditor realiza duas tarefas: (1) em um cubo multidimensional de crédito, fixa o valor `Região = "Nordeste"` para gerar um subcubo bidimensional (`Produto × Trimestre`) e, em seguida, sobe o nível de granularidade de `Município` para `Estado`; e (2) precisa incorporar um painel do Power BI em um portal web institucional automatizando a gestão de *workspaces* e permissões via código. As operações OLAP realizadas em (1) e o recurso adequado em (2) são, respectivamente:
- **A)** *Dice* e *Drill-down*; Power Query M.
- **B)** *Pivot* e *Slice*; DAX `CALCULATE`.
- **C)** *Drill-down* e *Roll-up*; DirectQuery.
- **D)** *Slice* e *Roll-up*; Power BI REST APIs / Power BI Embedded.
- **E)** *Slice* e *Drill-down*; Power BI Desktop Gateway.

---

## Parte 3 — Gabarito Oficial Comentado (Equilíbrio Exato: 2A / 2B / 2C / 2D / 2E)

| Q | Gabarito | Tema Central |
|---|---|---|
| **01** | **A** | `Dense` default `activation=None` (linear) + `CrossEntropyLoss` PyTorch |
| **02** | **C** | `pandas.std(ddof=1)` vs. `numpy.std(ddof=0)` |
| **03** | **E** | `NLTK` *case-sensitive*, pontuação e impacto de remover `"não"` |
| **04** | **B** | `IsolationForest` (caminhos curtos; `-1` anomalia, `1` normal) |
| **05** | **D** | PyTorch `model.eval()` + `torch.no_grad()` desativando `Dropout` |
| **06** | **A** | `dplyr::mean(na.rm=FALSE)` vs. `pandas.mean(skipna=True)` |
| **07** | **C** | Cointegração Engle-Granger (ADF não rejeita $H_0$ → não cointegradas) |
| **08** | **E** | Spark *lazy* (transformações) vs. *eager* (ações) e *RDD lineage* |
| **09** | **B** | Pseudonimização (dentro da LGPD) + Privacidade Diferencial |
| **10** | **D** | OLAP *Slice* + *Roll-up* e Power BI REST APIs / Embedded |

### Comentários Cirúrgicos
- **Q01 (A):** No Keras/TensorFlow, `Dense(units=1)` sem `activation` aplica ativação **linear** (identidade), exatamente como cobrado na CVM 2024 Q26. **Erros:** (B/D) não aplica `ReLU` nem `sigmoid`; (C) `nn.CrossEntropyLoss` em PyTorch **já** aplica `LogSoftmax` internamente (passar `Softmax` antes é bug clássico); (E) não lança `ValueError`.
- **Q02 (C):** Pegadinha real de leitura de código: `pandas` adota `ddof=1` (desvio amostral, $s \approx 2{,}138$), enquanto `NumPy` adota `ddof=0` (desvio populacional, $\sigma = 2{,}0$). **Erros:** (A/D/E) inventam mecanismos inexistentes; (B) inverte os `ddof` das bibliotecas.
- **Q03 (E):** `stopwords.words("portuguese")` contém apenas minúsculas (`"eu"`, `"não"`, `"o"`). Assim, `"Eu"` (com inicial maiúscula) não bate no conjunto `sw` e permanece na lista; `"não"` e `"o"` são removidos; e `word_tokenize` separa `'!'` como token próprio → `['Eu', 'recebi', 'estorno', '!']`. Além disso, remover `"não"` destrói negações em NLP/Transformers (padrão CVM 2024 + DATAPREV 2026). **Erros:** (A/C) erram *case-sensitivity* e pontuação; (B) `"não"` está na lista de stopwords do NLTK; (D) `word_tokenize` não remove pontuação.
- **Q04 (B):** `IsolationForest` é não supervisionado, isola anomalias com menos divisões aleatórias e no `scikit-learn` retorna `-1` para anomalias e `1` para pontos normais. **Erros:** (A) não é supervisionado e inverte rótulos; (C) `DBSCAN` sofre severamente com a maldição da dimensionalidade; (D) `IQR` é univariado, não é o mecanismo do `IsolationForest`; (E) `contamination` define a proporção esperada de outliers e ajusta o limiar de `predict()`.
- **Q05 (D):** Em PyTorch, `nn.Dropout(p=0.2)` continua desligando neurônios aleatoriamente enquanto o módulo estiver em `train()` (padrão). Na inferência, é obrigatório `modelo.eval()` e `torch.no_grad()`. **Erros:** (A/B/C) `Tanh`, `Linear` e ausência de `Softmax` são determinísticos; (E) `Dropout` é usado justamente entre camadas ocultas.
- **Q06 (A):** Em R, `mean(c(1, 2, NA))` retorna `NA` porque `na.rm = FALSE` é o padrão; no `pandas`, `.mean()` usa `skipna=True` por padrão. **Erros:** (B/C) invertem ou igualam incorretamente; (D) `|>` é o pipe nativo do R desde a versão 4.1 e funciona com `dplyr`; (E) `.mean()` não calcula soma.
- **Q07 (C):** No teste ADF (Engle-Granger), $H_0$ é presença de **raiz unitária** (não estacionariedade dos resíduos). Com p-valor = 0,42 > 0,05, **não se rejeita $H_0$** → resíduos permanecem não estacionários → **não há cointegração** (risco de regressão espúria). **Erros:** (A/B/D) invertem a hipótese nula ou o critério do p-valor; (E) séries $I(1)$ podem sim ser cointegradas se existir combinação linear estacionária $I(0)$.
- **Q08 (E — V, F, V):** I é Verdadeira (MapReduce em disco vs. Spark em memória); II é **Falsa** porque inverte os conceitos (no Spark, **transformações** são *lazy* e **ações** são *eager*); III é Verdadeira (replicação HDFS vs. *RDD lineage*).
- **Q09 (B):** Manter tabela de correspondência de IDs caracteriza **pseudonimização** (art. 13, §4º da LGPD — continua sendo dado pessoal). Contra ataques de vinculação com bases externas, a **privacidade diferencial** oferece garantia matemática formal. **Erros:** (A) não é anonimização irreversível; (C) *k-anonymity* é vulnerável a ataques de homogeneidade e conhecimento externo; (D) assinatura digital dá integridade, autenticidade e não repúdio (não confidencialidade); (E) setor público continua sujeito aos princípios da LGPD (art. 23).
- **Q10 (D):** Fixar um valor de uma única dimensão (`Região = "Nordeste"`) é **Slice** (*Dice* seleciona múltiplos valores/faixas em 2+ dimensões); subir granularidade de Município → Estado é **Roll-up** (*Drill-down* desce para maior detalhe). Automação de gestão e incorporação web no Power BI usa **Power BI REST APIs / Power BI Embedded**.

---

## Parte 4 — Mini-Discursiva de Treino: Precisão Vocabular FGV (Até 30 linhas | 20 pontos)

**Enunciado:**
Durante a auditoria de um modelo preditivo em produção no Banco Central, uma equipe identificou queda abrupta de desempenho de 94% para 72% de acurácia, além de inconsistência entre resultados reproduzidos em R e Python e exposição indevida de uma tabela com IDs sequenciais vinculados a CPFs em base externa. Redija um texto técnico (até **30 linhas**) respondendo de forma direta e com terminologia exata:
1. **(7,0 pts)** Como diagnosticar se a queda de desempenho decorre de **ruído/valores fora do domínio**, **Data Drift** ou **Concept Drift**, citando métricas adequadas para cada caso.
2. **(6,0 pts)** Quais diferenças técnicas de implementação entre **R e Python** (tratamento de `NA`/`NaN`, `ddof` e modo `eval()` em redes neurais) podem comprometer a reprodutibilidade de auditorias.
3. **(4,0 pts)** Por que a substituição de CPF por ID sequencial não retira a base do escopo da **LGPD** e qual o papel da **privacidade diferencial** diante de ataques de vinculação.
4. **(3,0 pts)** Precisão vocabular (atenção ao desconto FGV de **−0,5 pt/erro** em Seleção Vocabular) e norma culta.
