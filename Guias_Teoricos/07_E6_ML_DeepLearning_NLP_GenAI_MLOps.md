# Guia Teórico 07 — E6: Aprendizado de Máquina, Ciência de Dados e IA
**Peso na Prova:** 8 questões (8,9% da Objetiva — **Tier S**) + Tema Quente na Discursiva  
**Tópicos Cobertos:** E6.01 a E6.08 do Edital Verticalizado (Complementa [Caderno Inédito 01](file:///Users/emersonmendes/Desktop/BCB/Cadernos_Ineditos_FGV/01_Caderno_FGV_LLMs_RAG_Agentes_IA_Responsavel.md))

---

## 1. Paradigmas e Pré-Processamento sem Data Leakage (E6.01)
- **4 Paradigmas:**
  - *Supervisionado:* dados rotulados ($X, Y$) — Classificação (discreto) e Regressão (contínuo).
  - *Não Supervisionado:* sem rótulos ($X$) — Agrupamento (*clustering*), redução de dimensionalidade, detecção de anomalias, associação.
  - *Semissupervisionado:* poucos exemplos rotulados + muitos não rotulados (comum em fraude/supervisão onde rotular é caro).
  - *Aprendizado por Reforço (RL):* agente interage com ambiente observando estado, escolhendo ação sob uma política ($\pi$) para maximizar recompensa acumulada esperada (exploração vs. *exploitation*; usado em **RLHF** no alinhamento de LLMs!).
- **Encoding & Seleção de Atributos:**
  - *One-Hot Encoding:* variáveis nominais sem ordem (cuidado com alta cardinalidade → usar *Target Encoding* dentro da dobra de treino!).
  - *Ordinal Encoding:* apenas quando há ordem natural (`S1 > S2 > ... > S5`).
  - *Seleção de Atributos:* Métodos de **Filtro** (correlação, Informação Mútua, $\chi^2$), **Wrapper** (RFE — caro computacionalmente) e **Embutidos/Embedded** (L1 Lasso, importância em árvores).
- **Prevenção de Data Leakage (Pegadinha Máxima):**
  1. Nunca fazer `fit()` de *scaler*, *imputer*, PCA, SMOTE ou seleção de variáveis antes do `train_test_split` / `KFold` (usar `Pipeline`!).
  2. Nunca usar variáveis disponíveis somente **após** o evento-alvo (*target leakage* — ex.: `data_liquidacao` para prever quebra bancária).
  3. Em séries temporais ou transações ordenadas no tempo, usar **split temporal (*out-of-time*)**, nunca aleatório!

---

## 2. Modelos Clássicos de ML (E6.02)

| Algoritmo | Tipo / Funcionamento | Pontos Fortes | Cuidados / Exigências |
| :--- | :--- | :--- | :--- |
| **Regressão Linear / Logística** | Paramétrico linear / probabilidades via sigmoide | Alta interpretabilidade, rápido, baseline sólido | Sensível a *outliers* e colinearidade (sem regularização) |
| **k-NN** | Baseado em instância (*lazy learner*), distância aos $k$ vizinhos | Não paramétrico, simples | **Exige escalonamento**! Sofre com maldição da dimensionalidade e predição lenta em grandes bases |
| **Naive Bayes** | Probabilístico (Bayes), assume independência condicional entre features dado $Y$ | Muito rápido, excelente em texto/alta dimensão | Probabilidades mal calibradas se features forem altamente correlacionadas |
| **SVM** | Hiperplano de **margem máxima** + *kernel trick* (RBF, polinomial) para não linearidade | Forte em margens claras e alta dimensão | **Exige escalonamento**; caro para milhões de linhas |
| **Árvore de Decisão** | Partições recursivas (Gini / Entropia / MSE) | Interpretável, aceita não linearidades, **dispensa escala** | Alta variância (*overfitting* se não podar `max_depth`) |
| **Random Forest** | **Bagging:** árvores profundas independentes em paralelo + subconjunto aleatório de features | **Reduz variância**, robusto a ruído | Menos interpretável; pior em extrapolação |
| **Gradient Boosting / XGBoost / LightGBM** | **Boosting:** árvores rasas sequenciais sobre gradientes residuais | **Reduz viés**, estado da arte em dados tabulares | Propenso a *overfitting* se `learning_rate`/profundidade não forem regularizados (LightGBM usa crescimento *leaf-wise* mais rápido) |
| **k-means** | Particiona em $k$ centroides minimizando variância intra-cluster | Escalável, simples | **Exige $k$ prévio**, assume clusters esféricos, sensível a *outliers* e escala |
| **Hierárquico** | Aglomerativo/divisivo gerando dendrograma | Não exige $k$ a priori | Complexidade $O(n^2)$–$O(n^3)$ (inviável para milhões de linhas) |
| **DBSCAN** | Baseado em **densidade** ($\varepsilon$, `minPts`) | Acha formas arbitrárias, **dispensa $k$**, marca **outliers como ruído** | Sofre com densidades muito variáveis |
| **PCA** | Projeção ortogonal em componentes principais de máxima variância | Reduz dimensionalidade e colinearidade | **Não supervisionado** (ignora $Y$!), assume linearidade e **exige padronização** prévia |

---

## 3. Validação, Regularização, Métricas e Desbalanceamento (E6.03)
- **Compromisso Viés-Variância:** Erro Total = $\text{Viés}^2 + \text{Variância} + \text{Ruído Irredutível}$.
  - *Underfitting* (alto viés): modelo simples demais; erro alto no treino e no teste.
  - *Overfitting* (alta variância): memoriza ruído; erro baixíssimo no treino e alto na validação.
- **Regularização:**
  - **L1 (Lasso):** $\lambda \sum |\beta_j|$ → **zera coeficientes** (faz seleção de atributos / esparsidade).
  - **L2 (Ridge):** $\lambda \sum \beta_j^2$ → encolhe pesos suavemente sem zerar; ótima com colinearidade.
  - **Elastic Net:** combina L1 + L2.
- **Validação Cruzada:** `KFold`, `StratifiedKFold` (preserva proporção das classes), `GroupKFold` (evita vazar clientes/bancos entre treino e validação), `TimeSeriesSplit` (temporal). *Tuning* de hiperparâmetros com *Grid/Random/Bayesian Search (Optuna)* dentro do treino (ou *nested CV*) — **nunca** tunar usando o conjunto de teste final!
- **Métricas & Desbalanceamento:**
  - **Acurácia falha em classes raras** (ex.: 99,8% de acurácia prevendo tudo negativo em fraude de 0,2%).
  - $\text{Precision} = \frac{VP}{VP + FP}$ (dos alertados, quantos são fraude?) | $\text{Recall (Sensibilidade)} = \frac{VP}{VP + FN}$ (das fraudes reais, quantas peguei?) | $\text{Especificidade} = \frac{VN}{VN + FP}$ | $F_1 = \frac{2 \cdot P \cdot R}{P + R}$.
  - **PR-AUC > ROC-AUC** em desbalanceamento severo (ROC-AUC usa taxa de falsos positivos $FP/(FP+VN)$, que fica artificialmente baixa quando $VN$ é gigantesco!).
  - *Regressão:* RMSE (penaliza mais erros grandes, mesma unidade de $Y$), MAE (robusto a *outliers*), $R^2$.
  - *Agrupamento:* Índice de Silhueta $\in [-1, 1]$ (quanto mais próximo de $+1$, melhor coesão e separação).
  - *Tratamento de desbalanceamento:* ajuste de **threshold** por matriz de custo, `class_weight='balanced'` e *oversampling* (**SMOTE** — **sempre aplicado APENAS dentro da dobra de treino!**).

---

## 4. Explicabilidade e MLOps (E6.04)
- **SHAP (*SHapley Additive exPlanations*):** teoria dos jogos cooperativos; atribuição aditiva exata e consistente do impacto de cada feature em predições **locais** (por alerta/banco) e **globais**. *Atenção:* SHAP explica o modelo (associação), **não** prova causalidade no mundo real!
- **MLOps e MLflow:**
  1. *Experiment Tracking:* registra parâmetros, métricas, código/commit e artefatos.
  2. *Model Registry:* versionamento formal e transição de estágios (*Staging → Production → Archived*) com aprovação.
  3. *Deploy & Monitoramento:* CI/CD/CT (*Continuous Training*), canary/shadow deploy, monitoramento de **Data Drift** (mudança em $P(X)$ via PSI/KS) e **Concept Drift** (mudança em $P(Y \mid X)$).

---

## 5. Deep Learning, NLP e Transformers (E6.05)
- **Redes Neurais & Backpropagation:** camadas densas exigem **funções de ativação não lineares** (ReLU $\max(0,x)$, GELU em Transformers, Sigmoide saída binária, Softmax saída multiclasse), pois empilhar camadas lineares equivale a uma única camada linear! *Backpropagation* aplica a **regra da cadeia** de trás para frente com otimizadores (SGD, Adam/AdamW). Regularização via *Dropout*, *Weight Decay* e *Early Stopping*.
- **CNNs:** convoluções com filtros compartilhados exploram localidade espacial (visão computacional e sinais).
- **RNNs (LSTM / GRU):** estado recorrente sequencial; sofrem de processamento sequencial lento (não paralelizam tokens no treino) e **desvanecimento de gradiente** em textos muito longos.
- **PyTorch:** framework baseado em tensores com aceleração GPU e diferenciação automática (**`autograd`**) sobre **grafos computacionais dinâmicos** (*define-by-run*).
- **NLP Clássico vs. Transformers:**
  - *Tokenização* (palavras vs. subpalavras BPE/WordPiece), *Bag of Words (BoW)*, *TF-IDF* (penaliza termos muito frequentes no corpus), *NER* (Reconhecimento de Entidades Nomeadas).
  - **Transformer:** substitui recorrência por **Self-Attention** (computa relação direta entre quaisquer pares de tokens em $O(1)$ passos sequenciais com complexidade $O(n^2)$ no comprimento $n$, permitindo paralelização massiva) + **Positional Encoding** para injetar noção de ordem dos tokens!

---

## 6. LLMs, RAG, Agentes, Multimodal e Segurança GenAI (E6.06–E6.08)
- **Ciclo de LLM:** **Pré-treino** autossupervisionado (*next-token prediction* em corpus massivo) → **SFT** (*Supervised Fine-Tuning* em instruções) → **Alinhamento** (**RLHF** ou **DPO** para segurança, utilidade e formato).
- **Embeddings & Bancos Vetoriais:** vetores densos semânticos; comparação via **similaridade de cosseno** (equivalente ao produto interno em vetores L2-normalizados). Índices aproximados **ANN** como **HNSW** e **IVF** permitem busca em milissegundos em milhões de vetores.
- **RAG (*Retrieval-Augmented Generation*):** preferível ao *fine-tuning* quando a base muda rápido, exige **citação verificável (grounding)** e menor custo.
  - Fluxo: *Chunking* (respeitando seções/artigos + *overlap*) → **Busca Híbrida** (BM25 lexical para códigos exatos como `"Resolução BCB 304"` + vetorial semântica) → **Reranking** (*cross-encoder* reordena os top candidatos para o top-$k$ final) → Geração fundamentada no contexto.
  - **Métricas de Avaliação RAG (RAGAS):** *Context Precision / Recall* (qualidade da recuperação) + **Faithfulness / Groundedness** (fidelidade ao contexto — detecta alucinação!) + *Answer Relevance*.
- **Engenharia de Prompts e Agentes:**
  - *Zero-shot / Few-shot* (exemplos no contexto), *Chain-of-Thought* (raciocínio passo a passo), **Saída Estruturada** (JSON Schema + temperatura baixa + validação determinística).
  - **Agentes de IA:** LLM + Planejamento (ReAct) + Uso de Ferramentas (*Tool Calling*) + Memória (curto prazo na janela de contexto; longo prazo em banco externo) + Orquestração Multiagente. Exigem limite de passos (`max_steps`), logs auditáveis e *circuit breakers*.
- **IA Multimodal e Difusão (conceitual):** modelos multimodais integram texto, imagem, áudio e documentos nativamente; **modelos de difusão** aprendem a reverter adição iterativa de ruído gaussiano para gerar imagens/áudios.
- **Avaliação e Limitações:** *benchmarks* estáticos sofrem de contaminação de dados; *LLM-as-a-judge* sofre vieses (posição, verbosidade, auto-preferência).
- **Segurança GenAI (Cobrança Certa!):**
  - *Alucinações / Erros factuais:* mitigar com RAG, *grounding*, citação obrigatória e verificação independente de códigos/números sugeridos por IA.
  - *Prompt Injection (Direta ou Indireta em PDFs/Web):* mitigar com **segregação dados vs. instruções**, **privilégio mínimo nas ferramentas**, *guardrails* de entrada/saída e **aprovação humana (*human-in-the-loop*)** antes de ações sensíveis.
  - *Vazamento de dados sigilosos:* isolamento em nuvem privada/on-prem, redação/mascaramento de PII antes do prompt, política de retenção zero com provedores e RBAC/ABAC aplicado **também na busca do banco vetorial**.
