# Guia Teórico 05 — E4: Probabilidade, Estatística, Econometria, Causalidade e EVT
**Peso na Prova:** 10 questões (11,1% da Objetiva — **Tier S**) + Altíssima incidência na Discursiva  
**Tópicos Cobertos:** E4.01 a E4.08 do Edital Verticalizado (Complementa o [Formulário 01](file:///Users/emersonmendes/Desktop/BCB/Resumos_Estrategicos/01_Formulario_Estatistica_Econometria_ML.md))

---

## 1. Estatística Descritiva, Escalas e Forma (E4.01)
- **Escalas de Medição (Stevens):**
  - *Nominal:* categorias sem ordem (UF, banco). Moda.
  - *Ordinal:* categorias ordenadas sem distância fixa (rating S1–S5, Likert). Mediana, quartis.
  - *Intervalar:* diferença numérica significativa, **zero arbitrário** (temperatura °C, ano calendário — razões não fazem sentido). Média, DP.
  - *Razão:* zero absoluto real (saldo, valor de crédito, inadimplência). Todas as operações estatísticas.
- **Posição vs. Outliers:** Média é sensível a extremos; **Mediana e Moda** são robustas. Em distribuição **assimétrica à direita** (ex.: renda, valor de operações): $\text{Moda} < \text{Mediana} < \text{Média}$.
- **Dispersão:** Variância ($s^2$), Desvio Padrão ($s$), **Coeficiente de Variação ($CV = s/\bar{x}$)** (adimensional — compara variabilidade entre escalas diferentes!), **IQR ($Q_3 - Q_1$)** (robusto a *outliers*).
- **Forma:**
  - *Assimetria (Skewness):* $=0$ simétrica; $>0$ cauda longa à direita; $<0$ cauda longa à esquerda.
  - *Curtose (Excesso):* $=0$ Mesocúrtica (Normal); $>0$ Leptocúrtica (pico alto e **caudas mais pesadas**); $<0$ Platicúrtica (achatada).
- **Associação:** Covariância (depende da escala), **Correlação de Pearson** $r \in [-1, 1]$ (relação **linear**; sensível a *outliers*), **Spearman** $\rho$ (postos/monotônica, robusta a *outliers*). Correlação zero **não** implica independência!

---

## 2. Probabilidade, Variáveis Aleatórias e Distribuições (E4.02)
- **Probabilidade Condicional & Independência:**
  $$P(A \mid B) = \frac{P(A \cap B)}{P(B)} \qquad \text{Independência: } P(A \cap B) = P(A)P(B)$$
  - *Pegadinha clássica:* Eventos **mutuamente exclusivos** ($P(A \cap B) = 0$) com probabilidades positivas **NÃO** são independentes (se um ocorre, o outro tem chance zero!).
- **Teorema de Bayes:** $P(F \mid A) = \frac{P(A \mid F)P(F)}{P(A \mid F)P(F) + P(A \mid \neg F)P(\neg F)}$. Atenção ao **paradoxo da taxa-base** em eventos raros (fraude 1%).
- **Propriedades de Esperança e Variância:**
  $$E[aX + bY] = aE[X] + bE[Y] \quad \text{(sempre)}$$
  $$\text{Var}(aX + bY) = a^2\text{Var}(X) + b^2\text{Var}(Y) + 2ab\,\text{Cov}(X, Y)$$
  *(Pegadinha: se $X$ e $Y$ são independentes, $\text{Var}(X - Y) = \text{Var}(X) + \text{Var}(Y)$ — variâncias **SOMAM** mesmo na subtração!)*

| Distribuição | Parâmetros | Média / Variância | Uso Clássico |
| :--- | :---: | :---: | :--- |
| **Binomial** | $n, p$ | $\mu = np$, $\sigma^2 = np(1-p)$ | Contagem de sucessos em $n$ ensaios independentes de Bernoulli |
| **Poisson** | $\lambda > 0$ | $\mu = \lambda$, $\sigma^2 = \lambda$ | Contagem de eventos raros por unidade de tempo/espaço ($\text{média} = \text{variância}$) |
| **Normal** | $\mu, \sigma^2$ | $\mu$, $\sigma^2$ | Erros, médias amostrais (TCL); 68% ($\pm 1\sigma$), 95% ($\pm 1{,}96\sigma$), 99,7% ($\pm 3\sigma$) |
| **$t$ de Student** | $\nu$ (gl) | $\mu=0$, $\text{Var}=\frac{\nu}{\nu-2}$ ($\nu>2$) | Inferência para média quando $\sigma$ populacional é desconhecido; caudas mais pesadas que Normal |
| **Qui-Quadrado ($\chi^2$)** | $k$ (gl) | $\mu=k$, $\sigma^2=2k$ | Soma de $k$ normais padrão ao quadrado; testes de aderência, independência e variância |

---

## 3. Amostragem, Estimação e Testes de Hipóteses (E4.03)
- **Amostragem Probabilística:**
  - *Aleatória Simples (AAS):* mesma probabilidade a todos.
  - *Estratificada:* divide em estratos homogêneos (ex.: porte S1–S5) e sorteia dentro de cada um → **reduz variância/erro amostral** quando estratos diferem entre si.
  - *Por Conglomerados:* sorteia grupos naturais heterogêneos (ex.: agências inteiras) → reduz custo logístico, geralmente **aumenta** erro amostral frente à AAS.
  - *Sistemática:* a cada $k$ elementos após início aleatório.
- **Viés vs. Erro Amostral:** aumentar $n$ reduz o **erro amostral** ($\sigma/\sqrt{n}$), mas **NÃO corrige viés de seleção**!
- **Estimação e Intervalo de Confiança (IC):**
  - IC 95% para $\mu$: $\bar{x} \pm z_{\alpha/2}\frac{\sigma}{\sqrt{n}}$. Interpretação frequentista correta: em repetições infinitas da amostragem, **95% dos intervalos construídos conterão o parâmetro fixo $\mu$** (NÃO é "95% de chance de $\mu$ estar dentro deste intervalo já calculado").
- **Testes de Hipóteses, p-valor, Erros e Poder:**
  - **p-valor:** $P(\text{estatística tão ou mais extrema} \mid H_0 \text{ verdadeira})$. Rejeita $H_0$ se $p\text{-valor} \le \alpha$.
  - **Erro Tipo I ($\alpha$):** rejeitar $H_0$ sendo $H_0$ verdadeira (falso positivo).
  - **Erro Tipo II ($\beta$):** não rejeitar $H_0$ sendo $H_1$ verdadeira (falso negativo). **Poder = $1 - \beta$**.
  - **Como aumentar o Poder:** aumentar $n$ (melhor forma!), aumentar $\alpha$, aumentar tamanho do efeito esperado ou reduzir $\sigma$ (melhor desenho experimental/estratificação).
- **Testes Não Paramétricos (dispensam normalidade):**
  - *Mann-Whitney (Wilcoxon rank-sum):* 2 grupos **independentes**.
  - *Wilcoxon signed-rank:* 2 amostras **pareadas** (antes/depois).
  - *Kruskal-Wallis:* 3 ou mais grupos independentes (equivalente não paramétrico da ANOVA 1 fator).
  - *Qui-quadrado ($\chi^2$) / Exato de Fisher:* associação entre variáveis categóricas.

---

## 4. Econometria Aplicada, GLM e Séries Temporais (E4.04–E4.05)

### 4.1 Modelo Clássico de Regressão Linear (MQO) e Diagnósticos
- **Teorema de Gauss-Markov:** sob as hipóteses clássicas (linearidade, amostra aleatória, ausência de colinearidade perfeita, $E[u\mid X]=0$ e homocedasticidade), o MQO é **BLUE** (*Best Linear Unbiased Estimator*).

| Problema Econométrico | Impacto no MQO | Diagnóstico | Solução / Tratamento |
| :--- | :--- | :--- | :--- |
| **Multicolinearidade imperfeita** | **Não gera viés** (continua BLUE); **infla erros-padrão**, $t$ cai mesmo com $R^2$ e $F$ altos | Matriz de correlação, **$VIF > 10$** | Remover variável redundante, PCA ou regularização Ridge/Lasso |
| **Heterocedasticidade** ($\text{Var}(u_i\mid X)\neq \sigma^2$) | **Não gera viés**, mas invalida erros-padrão usuais e testes $t/F$ | Testes de **White** ou **Breusch-Pagan** | **Erros-padrão robustos (White / HC)** ou MQP (WLS) |
| **Autocorrelação serial** ($\text{Cov}(u_t, u_{t-k})\neq 0$) | **Não gera viés** (sem defasagem de $Y$ nos regressores), mas invalida erros-padrão | Testes de **Durbin-Watson** ($DW \approx 2$ = sem autocorr.), Breusch-Godfrey, Wooldridge (painel) | Erros-padrão **Newey-West (HAC)** ou clusterizados por indivíduo |
| **Endogeneidade** ($\text{Cov}(X, u)\neq 0$: variável omitida, simultaneidade, erro de medida) | **Gera VIÉS e INCONSISTÊNCIA** (o erro mais grave!) | Teste de **Hausman / Durbin-Wu-Hausman** | **Variáveis Instrumentais (VI / MQ2E)**, Painel FE, ou métodos causais |

- **Variáveis Instrumentais (IV / 2SLS):** um instrumento válido $Z$ deve satisfazer duas condições: **(1) Relevância:** $\text{Cov}(Z, X) \neq 0$ (testável via estatística $F > 10$ no 1º estágio); **(2) Exogeneidade / Restrição de Exclusão:** $\text{Cov}(Z, u) = 0$ (só afeta $Y$ através de $X$ — não testável diretamente quando exatamente identificado!).

### 4.2 Regressão Logística e Modelos Lineares Generalizados (GLM)
- **Estrutura GLM:** componente aleatório (Família Exponencial) + preditor linear $\eta = X\beta$ + **função de ligação** $g(\mu) = \eta$.
  - *Normal / Identidade:* Regressão Linear.
  - *Bernoulli-Binomial / Logit:* Regressão Logística: $\ln\left(\frac{p}{1-p}\right) = X\beta \Rightarrow \text{Odds Ratio} = e^{\beta_j}$.
  - *Poisson / Log:* dados de contagem ($\ln(\lambda) = X\beta$, $e^{\beta_j}$ = razão de taxas de incidência); se houver superdispersão ($\text{Var} > \text{Média}$), usar **Binomial Negativa** ou Quasi-Poisson.
  - *Gamma / Log:* custos/perdas contínuas positivas assimétricas à direita.

### 4.3 Dados em Painel
- **Pooled OLS:** ignora estrutura de painel; viesado se $\alpha_i$ não observado correlacionar-se com $X_{it}$.
- **Efeitos Fixos (FE):** transforma variáveis (*within* ou 1ª diferença), eliminando $\alpha_i$ constante no tempo; consistente mesmo se $\text{Cov}(X_{it}, \alpha_i) \neq 0$, mas **não estima variáveis invariantes no tempo** (ex.: gênero, UF da sede).
- **Efeitos Aleatórios (RE):** assume $\text{Cov}(X_{it}, \alpha_i) = 0$; mais eficiente se a hipótese valer e permite estimar variáveis fixas no tempo.
- **Teste de Hausman:** $H_0$: RE é consistente e eficiente (preferir RE). Se $p < 0{,}05$, rejeita $H_0$ → usar **Efeitos Fixos (FE)**.

### 4.4 Séries Temporais e ARIMA
- **Decomposição:** Tendência ($T_t$), Sazonalidade ($S_t$), Ciclo ($C_t$) e Ruído Irregular ($I_t$).
- **Estacionariedade Fraca:** média constante, variância constante e autocovariância depende apenas da defasagem $k$.
- **Testes de Raiz Unitária:**
  - **ADF (*Augmented Dickey-Fuller*) / Phillips-Perron:** **$H_0$: existe raiz unitária (NÃO estacionária)**. Logo, $p$-valor baixo ($< 0{,}05$) indica série **estacionária**!
  - **KPSS:** **$H_0$: série É estacionária** (sentido inverso do ADF!).
- **ARIMA$(p, d, q)$ e SARIMA$(p,d,q)(P,D,Q)_s$:**
  - $p$: ordem autorregressiva (AR — identificada pelo corte na **PACF**).
  - $d$: ordem de diferenciação para tornar a série estacionária.
  - $q$: ordem de médias móveis (MA — identificada pelo corte na **ACF**).
  - Diagnóstico de resíduos: **Teste de Ljung-Box** ($H_0$: resíduos são ruído branco — queremos $p > 0{,}05$!).
  - Validação: **nunca** use *k-fold* aleatório! Use janela expansiva ou deslizante (*TimeSeriesSplit*).

---

## 5. Sobrevivência, Inferência Causal, Experimentos e EVT (E4.06–E4.08)

### 5.1 Análise de Sobrevivência (E4.06)
- **Censura à direita:** indivíduo/contrato não sofreu o evento até o fim do acompanhamento ou saiu da amostra antes (*quitou antecipadamente*). **Jamais excluir censurados** (introduziria viés severo!).
- **Função de Sobrevivência $S(t) = P(T > t)$:** não crescente, começa em $S(0)=1$.
- **Taxa de Risco (*Hazard Function*) $h(t)$:** risco instantâneo do evento em $t$, dado que sobreviveu até $t$.
- **Kaplan-Meier:** estimador **não paramétrico** em escada que mantém censurados no *risk set* até a data da censura; compara grupos pelo **Teste Log-Rank**.
- **Modelo de Cox:** **semiparamétrico** ($h(t\mid X) = h_0(t)\exp(X\beta)$) — não precisa assumir distribuição para $h_0(t)$. $e^{\beta}$ é a **Hazard Ratio (HR)**. Pressuposto-chave: **riscos proporcionais** constantes no tempo, testado pelos **resíduos de Schoenfeld**.

### 5.2 Inferência Causal (E4.07)
- **Problema Fundamental da Inferência Causal:** nunca observamos simultaneamente $Y_i(1)$ e $Y_i(0)$ para a mesma unidade (contrafactual ausente). Comparação simples gera **viés de seleção**.
- **Métodos Quase-Experimentais:**
  1. **Propensity Score Matching (PSM):** pareia tratados e controles via $P(T=1\mid X)$. Só controla **observáveis** (ignorabilidade condicional) e exige **suporte comum** (*overlap*). Vulnerável a confundidores não observados!
  2. **Diferenças-em-Diferenças (DiD):** $(\bar{Y}_{T,\text{pós}} - \bar{Y}_{T,\text{pré}}) - (\bar{Y}_{C,\text{pós}} - \bar{Y}_{C,\text{pré}})$. Hipótese central: **tendências paralelas** (validada por gráficos de *event study* / pré-tendências). Não exige níveis pré-tratamento iguais!
  3. **Regressão Descontínua (RDD):** usa salto em um limiar (*cutoff*) de uma variável contínua (*running variable*). **Sharp RDD** (probabilidade salta de 0 para 1) vs. **Fuzzy RDD** (salto < 1, estimado via IV/LATE). Estima efeito **local** no limiar; invalida-se se houver **manipulação** do corte (checada pelo **Teste de Densidade de McCrary**).
  4. **Controle Sintético:** ideal quando há **1 unidade tratada agregada** (estado, país, segmento) e várias não tratadas (*donor pool*). Constrói contrafactual como **combinação convexa** (pesos $\ge 0$, soma $= 1$) reproduzindo o pré-tratamento; inferência via **testes de placebo** no espaço e no tempo.

### 5.3 Desenho de Experimentos, Testes A/B, Reamostragem e EVT (E4.08)
- **Testes A/B:** aleatorização garante balanceamento em observáveis e não observáveis. Cuidados FGV: calcular tamanho amostral prévio com base em $\alpha$, poder ($1-\beta$) e **MDE** (*Minimum Detectable Effect*), evitar *peeking* contínuo (infla Erro Tipo I) e verificar **SUTVA** (ausência de interferência/contágio entre grupos A e B).
- **Métodos de Reamostragem:**
  - *Bootstrap:* reamostragem **com reposição** de tamanho $n$ para estimar erros-padrão e ICs sem suposição paramétrica.
  - *Testes de Permutação:* embaralha rótulos de tratamento (**sem reposição**) para gerar a distribuição empírica exata sob $H_0$.
- **Teoria de Valores Extremos (EVT) — Risco de Cauda:**
  - Modelos normais subestimam perdas extremas (*cisnes negros*).
  - **Abordagem 1 — Block Maxima → GEV** (*Generalized Extreme Value*, parâmetro de forma $\xi$):
    - $\xi > 0$ (Fréchet): **cauda pesada** (lei de potência — crises financeiras/fraudes extremas).
    - $\xi = 0$ (Gumbel): cauda leve exponencial (Normal, Exponencial).
    - $\xi < 0$ (Weibull): cauda limitada superiormente.
  - **Abordagem 2 — POT (*Peaks Over Threshold*) → GPD** (Distribuição Generalizada de Pareto): modela todos os excessos $Y - u$ acima de um limiar alto $u$ (aproveita mais dados que Block Maxima!).
    - **Trade-off da escolha de $u$:** $u$ muito baixo → **viés** (cauda não convergiu para GPD); $u$ muito alto → poucos dados → **variância** alta dos estimadores. (Ferramenta diagnóstica: gráfico *Mean Residual Life*).
