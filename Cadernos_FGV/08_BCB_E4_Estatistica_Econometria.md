# Caderno 08 — `08_BCB_E4_Estatistica_Econometria`
## Módulo II (E4): Probabilidade, Estatística, Econometria e Inferência (10 questões na prova | Meta: 25q/semana)
**Filtro de referência:** Banca FGV | 2020–2026 | Nível Superior (CVM, STN, RFB, Bacen, BNDES, SEFAZ, IBGE, IPEA) + Cebraspe/ANPEC (Causalidade, Sobrevivência, EVT)  
**Formato:** 10 Questões Objetivas inéditas estilo FGV + 1 Questão Discursiva (até 30 linhas / 20 pontos)  
**Instrução:** Resolva todas antes de consultar o gabarito comentado ao final.

---

## Parte I — Questões Objetivas

### Questão 01 (Teorema de Bayes — Detecção de Fraude)
Em um sistema de pagamentos, 1% das transações são efetivamente fraudulentas ($P(F) = 0{,}01$). Um modelo antifraude possui sensibilidade (taxa de verdadeiros positivos) de 90% ($P(A \mid F) = 0{,}90$) e taxa de falsos positivos de 5% ($P(A \mid \neg F) = 0{,}05$).

Dado que o modelo gerou um alerta ($A$) para uma transação, a probabilidade aproximada de que ela seja **realmente fraudulenta** ($P(F \mid A)$) é:

A) 15,4%.  
B) 90,0%.  
C) 1,0%.  
D) 5,0%.  
E) 50,0%.
---

### Questão 02 (Testes de Hipóteses — Erros Tipo I e II e Poder)
Ao dimensionar um teste de hipóteses para verificar se a taxa média de inadimplência de uma carteira subiu acima do limite regulatório ($H_0: \mu \le \mu_0$ vs. $H_1: \mu > \mu_0$), um analista reduz o nível de significância $\alpha$ de 5% para 1%, mantendo o tamanho da amostra $n$ e o tamanho do efeito fixos.

Como consequência direta dessa alteração:

A) tanto o Erro Tipo I quanto o Erro Tipo II diminuem simultaneamente.  
B) a probabilidade de Erro Tipo I aumenta e o poder do teste aumenta.  
C) o $p$-valor calculado a partir da mesma amostra também muda obrigatoriamente.  
D) a probabilidade de Erro Tipo I ($\alpha$) diminui, porém a probabilidade de Erro Tipo II ($\beta$) aumenta e o poder estatístico ($1 - \beta$) diminui.  
E) o poder estatístico permanece rigorosamente inalterado.
---

### Questão 03 (Regressão Linear Múltipla — Multicolinearidade)
Em um modelo de regressão linear múltipla estimado por Mínimos Quadrados Ordinários (MQO) para explicar o *spread* bancário, dois regressores apresentam correlação amostral de 0,98 e Fator de Inflação da Variância (VIF) superior a 40 (multicolinearidade severa, porém imperfeita).

Acerca dos efeitos dessa multicolinearidade sobre o estimador MQO (mantidas as demais hipóteses clássicas):

A) a matriz $(X^TX)$ torna-se singular, impossibilitando matematicamente qualquer estimação.  
B) os estimadores MQO permanecem não viesados (e BLUE), mas seus erros-padrão tornam-se muito elevados, gerando intervalos de confiança amplos e baixa significância individual ($t$ pequenos) mesmo quando o $R^2$ e o teste $F$ global são altos.  
C) os estimadores MQO tornam-se viesados e inconsistentes.  
D) o $R^2$ do modelo cai obrigatoriamente para zero.  
E) os resíduos deixam automaticamente de somar zero.
---

### Questão 04 (Regressão Logística e Modelos Lineares Generalizados — GLM)
Em uma regressão logística binária modelando a probabilidade de *default* ($Y \in \{0,1\}$), o coeficiente estimado para uma variável explicativa $X_1$ foi $\hat{\beta}_1 = 0{,}693$ (considere $e^{0{,}693} \approx 2$).

A interpretação correta desse coeficiente (mantidas constantes as demais variáveis) é que o aumento de 1 unidade em $X_1$:

A) indica correlação linear de Pearson igual a 0,693 entre $X_1$ e $Y$.  
B) aumenta a probabilidade de *default* em exatos 69,3 pontos percentuais.  
C) reduz o log-odds em 50%.  
D) multiplica a **razão de chances (*odds*)** de *default* ($\frac{p}{1-p}$) por aproximadamente 2 (aumento de 100% nas chances).  
E) duplica obrigatoriamente a probabilidade $p$ de *default*, mesmo que $p$ inicial seja 0,70.
---

### Questão 05 (Dados em Painel — Efeitos Fixos vs. Aleatórios)
Considere um painel de bancos observados ao longo de 16 trimestres: $y_{it} = \beta x_{it} + \alpha_i + u_{it}$, onde $\alpha_i$ representa características não observáveis invariantes no tempo de cada banco.

Sobre os estimadores de **Efeitos Fixos (FE)** e **Efeitos Aleatórios (RE)**:

A) o estimador de Efeitos Fixos permite estimar diretamente coeficientes de variáveis que não variam no tempo (como a região geográfica fixa da sede do banco).  
B) o estimador de Efeitos Fixos elimina $\alpha_i$ (via transformação *within* ou dummies) permanecendo consistente mesmo quando $\text{Cov}(x_{it}, \alpha_i) \neq 0$, ao passo que Efeitos Aleatórios exige $\text{Cov}(x_{it}, \alpha_i) = 0$ para ser consistente (sendo mais eficiente se essa hipótese valer).  
C) o estimador *Pooled OLS* sempre supera FE quando $\alpha_i$ está correlacionado com $x_{it}$.  
D) Efeitos Aleatórios elimina completamente qualquer endogeneidade causada por variáveis omitidas constantes no tempo.  
E) o teste de Hausman tem como hipótese nula que Efeitos Aleatórios é inconsistente.
---

### Questão 06 (Séries Temporais — Modelos ARIMA)
Em um modelo $\text{ARIMA}(p, d, q)$ ajustado a uma série macroeconômica de inflação mensal:

A) $p$ é a ordem autorregressiva (AR), $d$ é o grau de diferenciação necessária para estacionariedade e $q$ é a ordem de médias móveis (MA) aplicada aos termos de erro passados.  
B) $p$ representa o número de diferenciações aplicadas para tornar a série estacionária.  
C) o parâmetro $d$ elimina a necessidade de testar estacionariedade ou checar os resíduos.  
D) um processo de ruído branco possui autocorrelação igual a 1 em todas as defasagens $k \ge 1$.  
E) um processo $\text{ARIMA}(1, 0, 0)$ é sempre não estacionário.
---

### Questão 07 (Análise de Sobrevivência — Censura e Cox)
Na modelagem de tempo até inadimplência de carteiras de crédito com **Análise de Sobrevivência**:

A) o modelo de Cox não admite dados censurados.  
B) a função de sobrevivência $S(t) = P(T > t)$ é sempre não decrescente com o tempo $t$.  
C) o estimador de Kaplan-Meier é não paramétrico e lida com censura à direita, enquanto o modelo semiparamétrico de Cox estima o efeito de covariáveis sobre a taxa de risco (*hazard rate*) assumindo riscos proporcionais ao longo do tempo.  
D) a censura à direita ocorre quando o evento de inadimplência já aconteceu antes do início do período de observação.  
E) o teste *log-rank* serve exclusivamente para testar normalidade dos resíduos de uma regressão linear.
---

### Questão 08 (Inferência Causal — Métodos Quase-Experimentais)
Associe corretamente cada método quase-experimental de inferência causal à sua estratégia principal de identificação:
1. Diferenças-em-Diferenças (DiD)
2. Regressão Descontínua (RDD)
3. Controle Sintético
4. *Propensity Score Matching* (PSM)

A) Todos os quatro métodos exigem sorteio aleatório perfeito (*RCT*) prévio.  
B) (4) elimina completamente o viés de variáveis não observáveis.  
C) (2) e (3) dispensam qualquer suposição de identificação causal.  
D) (1) Pareamento por observáveis; (2) Tendências paralelas; (3) Corte de elegibilidade; (4) Combinação convexa de doadores.  
E) (1) Tendências paralelas entre tratados e controles antes/depois; (2) Salto descontínuo na probabilidade de tratamento em um limiar (*cutoff*); (3) Combinação convexa ponderada de unidades doadoras para uma unidade tratada agregada; (4) Pareamento com base na probabilidade estimada de tratamento condicional a covariáveis observáveis.
---

### Questão 09 (Testes Não Paramétricos e Reamostragem)
Quando os pressupostos de normalidade de um teste $t$ de duas amostras independentes são fortemente violados em uma amostra pequena com forte assimetria e *outliers*, quais alternativas estatísticas são apropriadas?

A) Usar o teste de Durbin-Watson para comparar as duas medianas.  
B) Aplicar regressão linear simples ignorando a assimetria e removendo arbitrariamente metade dos dados.  
C) Teste de Mann-Whitney (Wilcoxon rank-sum) como alternativa não paramétrica, ou métodos de reamostragem como *bootstrap* / testes de permutação para construir intervalos de confiança e $p$-valores empíricos.  
D) Substituir o teste $t$ pelo coeficiente de determinação $R^2$.  
E) Aumentar o nível $\alpha$ para 50% para restaurar a normalidade.
---

### Questão 10 (Teoria de Valores Extremos — GEV e GPD)
Na avaliação de perdas extremas no sistema bancário via **Teoria de Valores Extremos (EVT)**, o parâmetro de forma $\xi$ (*shape parameter*) na Distribuição Generalizada de Valores Extremos (GEV) e na Distribuição Generalizada de Pareto (GPD) controla o comportamento da cauda.

Quando $\xi > 0$ (cauda pesada, domínio de Fréchet / Pareto), conclui-se que:

A) a distribuição possui um limite superior finito rigoroso para as perdas.  
B) o modelo reduz-se exatamente à distribuição Uniforme.  
C) todos os momentos de ordem finita existem obrigatoriamente, independentemente do quão grande seja $\xi$.  
D) o risco extremo é nulo acima do percentil 99%.  
E) a cauda decai lentamente (lei de potência), indicando maior probabilidade de eventos catastróficos extremos em comparação a distribuições de cauda leve como a Normal ou Exponencial ($\xi = 0$).
---

## Parte II — Questão Discursiva (Até 30 linhas | 20 pontos)

**Enunciado:**  
Você foi incumbido de avaliar o impacto de uma linha emergencial de liquidez do Banco Central sobre a taxa de juros cobrada por instituições financeiras em operações de crédito corporativo, utilizando dados em painel trimestrais de 120 bancos ao longo de 5 anos.

Redija uma resposta técnica clara abordando:
1. **Identificação econométrica (7 pontos):** explique por que uma regressão simples (*Pooled OLS*) pode gerar viés de seleção/endogeneidade e como **Efeitos Fixos** combinados a **Diferenças-em-Diferenças (DiD)** ajudam a mitigar esse problema, citando a hipótese de tendências paralelas.
2. **Diagnóstico do modelo (7 pontos):** descreva como diagnosticar e tratar três problemas econométricos clássicos nesse painel: **multicolinearidade**, **heterocedasticidade** e **autocorrelação serial** dos resíduos (incluindo erros-padrão robustos/clusterizados).
3. **Interpretação e comunicação de incertezas (6 pontos):** diferencie significância estatística ($p$-valor) de relevância econômica/prática e explique o papel de intervalos de confiança e testes de robustez na apresentação dos resultados à diretoria.

---

## Parte III — Gabarito Comentado e Espelho da Discursiva

| Questão | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Resposta** | **A** | **D** | **B** | **D** | **B** | **A** | **C** | **E** | **C** | **E** |

- **01 — A:** Teorema de Bayes: $P(F\mid A) = \frac{0{,}90 \times 0{,}01}{0{,}90 \times 0{,}01 + 0{,}05 \times 0{,}99} = \frac{0{,}009}{0{,}009 + 0{,}0495} = \frac{0{,}009}{0{,}0585} \approx 0{,}1538 = 15{,}4\%$. (Clássico paradoxo da taxa-base cobrado pela FGV!).
- **02 — D:** Com $n$ fixo, reduzir $\alpha$ torna mais difícil rejeitar $H_0$, aumentando $\beta$ (Erro Tipo II) e reduzindo o poder ($1-\beta$).
- **03 — B:** Multicolinearidade imperfeita **não** gera viés no MQO, mas infla variâncias/erros-padrão dos coeficientes individuais.
- **04 — D:** Na regressão logística, $e^{\beta_1}$ é a *odds ratio* (razão de chances), não variação linear direta na probabilidade.
- **05 — B:** FE remove $\alpha_i$ e tolera correlação entre $x_{it}$ e $\alpha_i$ (não estima variáveis invariantes no tempo); RE exige independência entre $x_{it}$ e $\alpha_i$.
- **06 — A:** $p$ = AR, $d$ = integrações/diferenciações, $q$ = MA.
- **07 — C:** Kaplan-Meier (não paramétrico) e Cox (semiparamétrico, riscos proporcionais) lidam adequadamente com censura à direita.
- **08 — E:** Mapeamento exato das quatro estratégias de inferência causal.
- **09 — C:** Mann-Whitney e *bootstrap*/permutação dispensam suposição de normalidade.
- **10 — E:** $\xi > 0$ caracteriza caudas pesadas (decrescimento em lei de potência, tipo Pareto/Fréchet), com risco extremo muito maior que a Normal.

### Espelho da Discursiva (20 pontos)
- **Item 1 (7 pts):** Explicar viés de seleção/variáveis omitidas (bancos com maior estresse ou perfil específico aderem à linha) (2,5 pts); uso de Efeitos Fixos de banco e tempo + DiD (com hipótese de tendências paralelas e checagem de pré-tendências/*event study*) (4,5 pts).
- **Item 2 (7 pts):** Multicolinearidade (diagnóstico via VIF; impacto nos erros-padrão; tratamento removendo redundâncias ou regularização); Heterocedasticidade e Autocorrelação serial em painel (testes como White/Breusch-Pagan e Wooldridge; tratamento com **erros-padrão robustos clusterizados por banco**) (7 pts).
- **Item 3 (6 pts):** Diferenciar significância estatística (em grandes amostras, efeitos minúsculos geram $p < 0{,}01$) de magnitude/relevância econômica (3 pts); reportar intervalos de confiança, análises de sensibilidade/placebo e limitações de validade externa (3 pts).
