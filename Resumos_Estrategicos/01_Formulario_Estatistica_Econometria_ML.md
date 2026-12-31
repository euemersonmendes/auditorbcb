# Resumo Estratégico 01 — Formulário de Estatística, Econometria e Machine Learning
**Concurso:** Auditor do Banco Central do Brasil (Edital nº 01/2026 — Perfil 3: Inteligência de Dados | Banca FGV)

---

## 1. Probabilidade e Inferência Estatística

| Conceito | Fórmula / Regra | Pegadinha Clássica FGV |
| :--- | :--- | :--- |
| **Teorema de Bayes** | $P(A\mid B) = \frac{P(B\mid A)\,P(A)}{P(B\mid A)P(A) + P(B\mid \neg A)P(\neg A)}$ | Paradoxo da taxa-base: alta sensibilidade em evento raro (1%) ainda gera maioria de falsos positivos. |
| **p-valor** | $P(\text{estatística tão ou mais extrema} \mid H_0 \text{ verdadeira})$ | **NUNCA** é $P(H_0 \mid \text{dados})$ nem $1 - P(H_1)$. |
| **Erros Tipo I e II** | $\alpha = P(\text{rejeitar } H_0 \mid H_0 \text{ verd.})$; $\beta = P(\text{não rejeitar } H_0 \mid H_1 \text{ verd.})$; Poder $= 1 - \beta$ | Com $n$ fixo, reduzir $\alpha$ (5%→1%) **aumenta $\beta$** e **reduz o poder**. |
| **Distribuições** | Binomial (n ensaios, p), Poisson (contagem rara $\lambda$, média = var), Normal, $t$-Student ($\sigma$ desconhecido), $\chi^2$ (aderência/independência) | Poisson exige média igual à variância; superdispersão pede Binomial Negativa. |
| **Não Paramétricos** | Mann-Whitney (2 indep.), Wilcoxon pareado (2 dep.), Kruskal-Wallis (3+ grupos) | Usar quando amostra pequena viola normalidade ou há forte assimetria/*outliers*. |

---

## 2. Econometria, Séries Temporais, Sobrevivência e Causalidade

| Método | Ideia Central / Hipótese de Identificação | Diagnóstico / Ponto de Atenção |
| :--- | :--- | :--- |
| **MQO — Multicolinearidade** | Alta correlação entre regressores ($VIF > 10$) | **Não** gera viés nem inconsistência; **infla erros-padrão** e reduz estatística $t$. |
| **Regressão Logística** | $\ln\left(\frac{p}{1-p}\right) = \beta_0 + \beta_1 X_1$ | $e^{\beta_1}$ = **Odds Ratio** (razão de chances), não variação linear em $p$. |
| **Painel: FE vs. RE** | FE elimina $\alpha_i$ constante no tempo (tolera $\text{Cov}(X,\alpha_i)\neq 0$); RE exige $\text{Cov}(X,\alpha_i)=0$ | Confrontar via **Teste de Hausman** ($H_0$: RE é consistente e eficiente). |
| **ARIMA$(p,d,q)$** | $p$ = AR, $d$ = diferenciações, $q$ = MA | Teste ADF ($H_0$: raiz unitária / **não estacionária**). Resíduos devem ser ruído branco. Nunca usar *k-fold* aleatório. |
| **Sobrevivência** | Censura à direita (não teve evento até fim/saída). Kaplan-Meier (não paramétrico) e Cox (semiparamétrico) | Jamais descartar censurados; Cox exige **riscos proporcionais** (resíduos de Schoenfeld). $e^\beta$ = *Hazard Ratio*. |
| **DiD** | Diferença entre evolução de tratados e controles antes/depois | Hipótese-chave: **tendências paralelas** (não exige níveis iniciais iguais). |
| **RDD (Sharp/Fuzzy)** | Salto descontínuo no tratamento em um limiar (*cutoff*) | Efeito **local**; invalida-se se houver manipulação no corte (**teste de McCrary**). |
| **PSM** | Pareia tratados e controles por $P(T=1\mid X)$ | Controla **apenas observáveis** (vulnerável a confundidores não observados); exige suporte comum. |
| **Controle Sintético** | Combinação convexa (pesos $\ge 0$, soma = 1) de doadores para 1 unidade tratada | Ideal para choque em 1 estado/país/instituição agregada; inferência via placebos. |
| **Valores Extremos (EVT)** | *Block Maxima* → **GEV**; *POT* (excessos acima de $u$) → **GPD (Pareto Generalizada)** | $\xi > 0$ = cauda pesada. Escolha de $u$: trade-off viés (u baixo) vs. variância (u alto). |

---

## 3. Machine Learning, Deep Learning e IA Generativa

| Tópico | Regra de Prova FGV |
| :--- | :--- |
| **Desbalanceamento** | Ignorar acurácia; usar **PR-AUC, F1, Recall, Precision** e ajuste de *threshold* por custo. |
| **L1 (Lasso) vs. L2 (Ridge)** | L1 ($\lambda \sum |\beta_j|$) zera pesos (seleção de atributos); L2 ($\lambda \sum \beta_j^2$) encolhe suavemente sem zerar. |
| **Bagging vs. Boosting** | Random Forest (paralelo, reduz **variância**); XGBoost/LightGBM (sequencial sobre gradientes, reduz **viés**). |
| **DBSCAN vs. k-means** | DBSCAN não exige $k$, acha formatos arbitrários e marca *outliers* como ruído; k-means exige $k$ e assume clusters esféricos. |
| **Data Leakage** | Nunca rodar `fit()` de scaler/imputer/seleção antes do *split*; usar `Pipeline` e *split* temporal em séries/transações. |
| **SHAP** | Valores de Shapley aditivos (explicação local + global); explica associação do modelo, **não** prova causalidade. |
| **Drift** | *Data drift* = muda $P(X)$; *Concept drift* = muda $P(Y\mid X)$. |
| **RAG vs. Fine-Tuning** | Conhecimento dinâmico + citação/auditoria = **RAG** (busca híbrida BM25+vetorial + *reranking*). *Faithfulness* = fidelidade ao contexto. |
| **Segurança GenAI** | *Indirect prompt injection* → privilégio mínimo nas ferramentas + segregação dados/instruções + *guardrails* + *human-in-the-loop*. |
