# Caderno 10 — `10_BCB_E6_ML_DeepLearning_GenAI`
## Módulo II (E6): Aprendizado de Máquina, Ciência de Dados e IA (8 questões na prova | Meta: 20q/semana)
**Filtro de referência:** Banca FGV | 2022–2026 | Nível Superior (CVM, TCU, CGU, STN, SEFAZ, Senado, Câmara) + Cebraspe/Cesgranrio (LLMs, RAG, Agentes, MLOps)  
**Formato:** 10 Questões Objetivas inéditas estilo FGV + 1 Questão Discursiva (até 30 linhas / 20 pontos)  
**Instrução:** Resolva todas antes de consultar o gabarito comentado ao final.

---

## Parte I — Questões Objetivas

### Questão 01 (Desbalanceamento de Classes e Métricas)
Um modelo supervisionado detecta transações de lavagem de dinheiro que representam apenas **0,2%** do volume total de operações. Um modelo trivial que classifica todas as transações como "lícitas" atinge 99,8% de acurácia.

Nesse cenário de desbalanceamento extremo, as métricas mais informativas para avaliar a capacidade real do modelo de identificar a classe minoritária (fraude) são:

A) Perplexidade do tokenizador.  
B) Índice de Silhueta e distância intra-cluster.  
C) RMSE e $R^2$ ajustado.  
D) **Precisão, Revocação (*Recall*), F1-Score e Área sob a Curva Precisão-Revocação (PR-AUC)**, complementadas pela matriz de confusão e custo assimétrico de falsos negativos vs. falsos positivos (pois até a ROC-AUC pode parecer otimista sob desbalanceamento severo).  
E) apenas acurácia global e especificidade.
---

### Questão 02 (Compromisso Viés-Variância e Regularização L1/L2)
Ao treinar modelos lineares penalizados para prever risco de crédito com 300 variáveis correlacionadas, o cientista de dados compara a regularização **Lasso (L1)** com a regularização **Ridge (L2)**.

A diferença matemática e prática fundamental entre L1 e L2 é que:

A) a regularização **L1 (Lasso)** penaliza a soma dos valores absolutos dos pesos ($\lambda \sum |\beta_j|$), tendendo a zerar coeficientes e gerar modelos esparsos (seleção de atributos), enquanto a **L2 (Ridge)** penaliza a soma dos quadrados ($\lambda \sum \beta_j^2$), encolhendo coeficientes correlacionados de forma suave sem zerá-los exatamente.  
B) ambas aumentam a variância do modelo para eliminar completamente o viés.  
C) a regularização L1/L2 dispensa a padronização prévia das variáveis explicativas em escalas distintas.  
D) a regularização L2 zera exatamente os coeficientes irrelevantes realizando seleção automática de atributos, enquanto a L1 nunca zera coeficientes.  
E) quanto maior o hiperparâmetro de penalização $\lambda$, maior tende a ser o *overfitting*.
---

### Questão 03 (Ensembles — Bagging/Random Forest vs. Gradient Boosting/XGBoost/LightGBM)
Comparando **Random Forest** (baseado em *Bagging*) com **Gradient Boosting** (como XGBoost e LightGBM):

A) XGBoost e LightGBM não suportam regularização nem ajuste de taxa de aprendizado (*learning rate*).  
B) Random Forest treina múltiplas árvores profundas de forma independente sobre amostras *bootstrap* e subconjuntos aleatórios de atributos para **reduzir principalmente a variância**; já Gradient Boosting treina árvores rasas de forma **sequencial**, ajustando cada nova árvore aos gradientes negativos (resíduos) da função de perda acumulada para **reduzir principalmente o viés**.  
C) Random Forest treina árvores sequencialmente corrigindo os resíduos da árvore anterior; Gradient Boosting treina árvores de forma independente em paralelo.  
D) Random Forest exige obrigatoriamente que todas as variáveis numéricas sejam normalizadas no intervalo $[0, 1]$.  
E) Árvores de decisão e ensembles baseados em árvores são incapazes de capturar relações não lineares.
---

### Questão 04 (Aprendizado Não Supervisionado — k-means, DBSCAN e PCA)
Uma equipe deseja agrupar comportamentos de transações financeiras com formatos arbitrários (não esféricos) e presença relevante de pontos isolados (*outliers*/anomalias) sem precisar fixar previamente o número $k$ de grupos.

Entre os algoritmos citados no edital, o mais adequado a esse requisito é:

A) **DBSCAN**, pois agrupa por densidade local (parâmetros $\varepsilon$ e `minPts`), identifica agrupamentos de formatos arbitrários, não exige informar $k$ previamente e rotula automaticamente pontos em regiões de baixa densidade como ruído/anomalias.  
B) k-means, pois descarta automaticamente *outliers* e não exige definir $k$.  
C) Regressão Logística Multinomial.  
D) Naive Bayes Gaussiano.  
E) PCA (*Principal Component Analysis*), pois é um algoritmo de clusterização supervisionada.
---

### Questão 05 (Vazamento de Dados — *Data Leakage*)
Qual das práticas abaixo introduz **vazamento de dados (*data leakage*)**, inflando artificialmente o desempenho na validação e causando queda severa em produção?

A) Ajustar o `StandardScaler` exclusivamente no conjunto de treino e aplicar os parâmetros salvos no conjunto de teste.  
B) Realizar validação cruzada temporal (*time-series split*) respeitando a ordem cronológica das transações.  
C) Usar `StratifiedKFold` em problemas de classificação com classes desbalanceadas.  
D) Selecionar os 20 atributos mais correlacionados com o alvo e calcular a imputação de médias sobre **todo o conjunto de dados antes de separá-lo em treino e teste**, ou incluir uma variável gerada somente *após* o evento de inadimplência (ex.: `data_negativacao`).  
E) Manter um conjunto de teste (*hold-out*) intocado até a avaliação final.
---

### Questão 06 (Deep Learning — Redes Neurais, CNN, RNN e PyTorch)
Sobre fundamentos de redes neurais profundas cobrados no edital:

A) *dropout* aumenta a coadaptação entre neurônios para acelerar o *overfitting*.  
B) funções de ativação não lineares (como ReLU, GELU ou sigmoide) são dispensáveis, pois empilhar camadas lineares sem ativação aumenta indefinidamente a capacidade não linear da rede.  
C) o algoritmo de *backpropagation* utiliza a regra da cadeia para calcular gradientes da função de perda em relação aos pesos; CNNs exploram localidade espacial via convoluções; RNNs modelam sequências com estado recorrente (sujeitas a desvanecimento de gradiente); e o PyTorch oferece diferenciação automática (*autograd*) sobre grafos computacionais dinâmicos.  
D) CNNs só funcionam com dados tabulares estruturados.  
E) a função ReLU ($f(x) = \max(0, x)$) sempre produz saídas negativas quando $x > 0$.
---

### Questão 07 (NLP, Transformers, Embeddings e RAG)
Em um sistema de **Geração Aumentada por Recuperação (RAG)** usando LLMs:

A) *fine-tuning* de pesos é a única forma de fornecer informações atualizadas a um LLM.  
B) RAG substitui completamente a necessidade de avaliar a fidelidade das respostas geradas.  
C) o *chunking* consiste em aumentar a temperatura do modelo para gerar respostas mais criativas.  
D) o mecanismo de atenção em Transformers ignora completamente o contexto entre palavras distantes.  
E) documentos são segmentados (*chunking*), convertidos em vetores semânticos (*embeddings*) e indexados em banco vetorial; na consulta, recuperam-se os trechos mais relevantes (podendo aplicar busca híbrida e *reranking*) para fundamentar (*grounding*) a resposta gerada pelo LLM e mitigar alucinações.
---

### Questão 08 (Engenharia de Prompts, Agentes e Sistemas Multiagentes)
Sobre engenharia de prompts e arquiteturas baseadas em **agentes de IA**:

A) *few-shot prompting* significa fornecer poucos ou nenhum dado de teste na avaliação final do modelo.  
B) a avaliação automatizada por "LLM-as-a-judge" é totalmente isenta de vieses (como viés de posição ou preferência por respostas mais longas).  
C) agentes de IA combinam um LLM como motor de raciocínio/planejamento com acesso a ferramentas externas (*tool use*), memória e ciclos de observação-ação, podendo operar em sistemas multiagentes coordenados — o que exige limites de execução, rastreabilidade e *guardrails* rigorosos.  
D) modelos de difusão são a principal arquitetura usada para consultas SQL determinísticas.  
E) agentes autônomos eliminam a necessidade de verificação humana de códigos ou pareceres gerados por IA.
---

### Questão 09 (Interpretabilidade e Explicabilidade — SHAP)
Sobre **SHAP (*SHapley Additive exPlanations*)** na explicação de modelos complexos (como XGBoost/LightGBM):

A) substitui a necessidade de validar o modelo em dados fora da amostra.  
B) fornece apenas importância global agregada, não permitindo explicar uma predição individual específica.  
C) só funciona para regressão linear simples com uma única variável.  
D) prova automaticamente relações causais reais entre as variáveis de entrada e o fenômeno econômico.  
E) baseia-se na teoria dos jogos cooperativos (valores de Shapley) para atribuir, de forma aditiva e consistente, a contribuição positiva ou negativa de cada atributo para desviar a predição individual em relação ao valor base (*expected value*).
---

### Questão 10 (MLOps, MLflow e Ciclo de Vida de Modelos)
Em uma plataforma de **MLOps** utilizando conceitos de **MLflow**:

A) o rastreamento de experimentos (*experiment tracking*) registra apenas o código-fonte, ignorando hiperparâmetros, métricas e versões de artefatos.  
B) o ciclo de vida gerenciado abrange rastreamento reprodutível de experimentos (parâmetros, métricas, artefatos), registro e versionamento de modelos (*Model Registry*), implantação controlada (*staging/production*) e monitoramento contínuo de desempenho, *data drift* e *concept drift*.  
C) uma vez implantado em produção, um modelo de ML nunca degrada se o código permanecer inalterado.  
D) *concept drift* é corrigido apenas aumentando o número de CPUs do servidor de inferência.  
E) versionar dados e modelos impede a realização de auditorias regulatórias.
---

## Parte II — Questão Discursiva (Até 30 linhas | 20 pontos)

**Enunciado:**  
Um modelo de aprendizado de máquina baseado em **XGBoost** será implantado no Banco Central para sinalizar operações financeiras suspeitas (classe positiva equivalente a 0,4% da base). Na fase de desenvolvimento, o modelo atingiu 99,5% de acurácia global, mas a equipe ainda não definiu estratégia contra vazamento de dados, explicabilidade para os auditores nem rotina de MLOps pós-implantação.

Redija uma resposta técnica estruturada abordando:
1. **Avaliação adequada e prevenção de vazamento (7 pontos):** explique por que a acurácia de 99,5% é inadequada nesse problema, indique as métricas corretas (PR-AUC, precisão, revocação, F1 e ajuste de limiar por custo) e cite cuidados contra *data leakage* (incluindo divisão temporal).
2. **Explicabilidade e mitigação de vieses (6 pontos):** detalhe como aplicar **SHAP** para oferecer transparência local e global aos auditores e como auditar o modelo contra vieses discriminatórios ou correlações espúrias.
3. **MLOps e monitoramento contínuo (7 pontos):** descreva os pilares de ciclo de vida com **MLflow** (rastreamento, versionamento e *Model Registry*) e como monitorar e responder a *data drift* e *concept drift* em produção.

---

## Parte III — Gabarito Comentado e Espelho da Discursiva

| Questão | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Resposta** | **D** | **A** | **B** | **A** | **D** | **C** | **E** | **C** | **E** | **B** |

- **01 — D:** Sob desbalanceamento extremo (0,2%), Precisão, Revocação, F1 e PR-AUC são muito mais informativas que acurácia (e até que ROC-AUC).
- **02 — A:** L1 (Lasso) promove esparsidade/seleção de variáveis; L2 (Ridge) reduz variância encolhendo pesos correlacionados suavemente.
- **03 — B:** Bagging/RF = árvores paralelas independentes (reduz variância); Boosting/XGBoost/LightGBM = árvores sequenciais sobre gradientes/resíduos (reduz viés).
- **04 — A:** DBSCAN detecta clusters de forma arbitrária, dispensa $k$ prévio e marca pontos isolados como ruído.
- **05 — D:** Pré-processamento/seleção de features sobre o dataset inteiro antes do *split* ou uso de variáveis pós-evento são os dois tipos clássicos de *data leakage*.
- **06 — C:** Síntese precisa de *backpropagation*, CNN, RNN e PyTorch (*autograd* dinâmico). Sem ativação não linear, múltiplas camadas lineares colapsam em uma única transformação linear.
- **07 — E:** Fluxo canônico de RAG (*chunking* → *embeddings* → busca híbrida/*reranking* → *grounding*).
- **08 — C:** Agentes = LLM + planejamento + ferramentas + memória + *guardrails*/rastreabilidade. *LLM-as-a-judge* sofre vieses conhecidos (posição, verbosidade, auto-preferência).
- **09 — E:** SHAP atribui contribuições aditivas locais e globais, mas explica associações aprendidas pelo modelo — não prova causalidade.
- **10 — B:** Pilares de MLOps/MLflow: *tracking*, *Model Registry*, deploy controlado e monitoramento de *drift*.

### Espelho da Discursiva (20 pontos)
- **Item 1 (7 pts):** Crítica à acurácia sob desbalanceamento de 0,4% (2 pts); métricas corretas (PR-AUC, Recall, Precision, F1 e calibração de *threshold* conforme custo operacional/risco) (2,5 pts); prevenção de *data leakage* via *split* temporal (*out-of-time*) e `Pipeline` ajustado apenas no treino, removendo variáveis pós-evento (2,5 pts).
- **Item 2 (6 pts):** Explicabilidade via SHAP (contribuição local por alerta para apoiar o auditor + importância global) (3,5 pts); avaliação de equidade/vieses por subgrupos e inspeção de variáveis *proxy* espúrias (2,5 pts).
- **Item 3 (7 pts):** Rastreamento de experimentos, artefatos e *Model Registry* com MLflow para reprodutibilidade/auditoria (3,5 pts); monitoramento de *data drift* (ex.: PSI/KS nas entradas) e *concept drift* (queda de métricas com rótulos reais), gatilhos de retreinamento controlado e *shadow/canary deployment* (3,5 pts).
