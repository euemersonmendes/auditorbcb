# Caderno Inédito Estilo FGV — 03
## Inferência Causal, Análise de Sobrevivência, Séries Temporais e Valores Extremos (E4)
**Concurso:** Auditor do Banco Central do Brasil (Edital nº 01/2026) — Perfil 3: Inteligência de Dados  
**Formato:** 10 Questões Objetivas (A–E) + 1 Questão Discursiva (até 30 linhas / 20 pontos)  
**Instrução:** Resolva primeiro sem consultar o gabarito comentado ao final do arquivo.

---

## Parte I — Questões Objetivas

### Questão 01 (Diferenças-em-Diferenças — DiD)
O Banco Central introduziu uma nova regra de requerimento de capital aplicável exclusivamente a bancos do segmento S2 a partir de janeiro de 2025, mantendo inalteradas as regras para bancos do segmento S3. Um pesquisador estima o impacto causal da medida sobre a concessão de crédito utilizando o estimador de **Diferenças-em-Diferenças (DiD)** comparando S2 (tratados) e S3 (controle) antes e depois de janeiro de 2025.

A hipótese fundamental de identificação necessária para que o estimador DiD seja não viesado para o efeito médio do tratamento nos tratados (ATT) é:

A) que os bancos S3 tenham migrado voluntariamente para o segmento S2 imediatamente após a publicação da norma.  
B) a ausência total de correlação serial nos resíduos de cada banco ao longo dos trimestres.  
C) que a distribuição do crédito siga necessariamente uma distribuição normal padrão com variância unitária.  
D) a hipótese de tendências paralelas (*parallel trends*), segundo a qual, na ausência da nova regra, a evolução média do crédito nos grupos S2 e S3 teria seguido trajetórias paralelas ao longo do tempo.  
E) que o nível médio de concessão de crédito dos bancos S2 e S3 seja exatamente idêntico no período pré-intervenção.
---

### Questão 02 (Propensity Score Matching — PSM)
Para avaliar o efeito de um programa voluntário de educação financeira promovido por cooperativas sobre a inadimplência dos associados, um analista aplicou **Propensity Score Matching (PSM)** com base em covariáveis observáveis (renda, idade, escolaridade e histórico de crédito).

A principal limitação metodológica do PSM em comparação a um experimento aleatorizado (RCT) é que o PSM:

A) exige que o grupo de tratamento seja sempre dez vezes maior que o grupo de controle.  
B) controla apenas o viés de seleção decorrente de características observáveis (hipótese de ignorabilidade condicional), permanecendo vulnerável a variáveis confundidoras não observáveis que afetem simultaneamente a adesão ao programa e a inadimplência.  
C) elimina automaticamente o problema de falta de suporte comum (*common support*) entre tratados e controles.  
D) produz apenas estimativas qualitativas, não permitindo o cálculo de erros-padrão ou intervalos de confiança.  
E) não pode ser aplicado quando há mais de duas covariáveis explicativas.
---

### Questão 03 (Regression Discontinuity Design — RDD)
Uma norma regulatória estabelece que instituições com ativos totais iguais ou superiores a R$ 10 bilhões devem submeter relatórios mensais de estresse de liquidez, enquanto instituições abaixo desse limiar enviam relatórios apenas semestrais. Um auditor propõe estimar o efeito causal dessa exigência usando **Regressão Descontínua (RDD)** nítida (*sharp RDD*) em torno do ponto de corte de R$ 10 bilhões.

Assinale a alternativa correta sobre a validade e a interpretação desse desenho:

A) O efeito estimado pelo RDD nítido generaliza-se automaticamente com igual validade externa para instituições com R$ 500 bilhões em ativos.  
B) O RDD exige aleatorização explícita por sorteio das instituições que ficarão acima ou abaixo do limiar.  
C) Quanto mais ampla a janela (*bandwidth*) de ativos incluída na regressão linear simples, menor tende a ser o viés de aproximação funcional ao redor do corte.  
D) No RDD nítido, a probabilidade de receber o tratamento varia continuamente entre 0 e 1 sem salto no ponto de corte.  
E) A validade da identificação fica comprometida se as instituições conseguirem manipular precisamente seus ativos para permanecer logo abaixo de R$ 10 bilhões (violando a continuidade da densidade ao redor do corte, testável via teste de McCrary).
---

### Questão 04 (Controle Sintético)
Um estado brasileiro adotou, de forma pioneira, um programa estadual de crédito subsidiado para microempresas em 2024, enquanto os demais 26 entes federativos não adotaram política semelhante. Para estimar o impacto agregado na geração de empregos formais nesse único estado tratado ao longo do tempo, um econometrista utiliza o método de **Controle Sintético (Synthetic Control)**.

Nessa metodologia, o contrafactual do estado tratado é construído como:

A) uma combinação convexa (pesos não negativos que somam 1) de unidades do grupo doador (*donor pool*), escolhida para reproduzir o mais fielmente possível a trajetória da variável de resultado e dos preditores do estado tratado no período pré-intervenção.  
B) uma regressão logística binária com penalização L1 sobre variáveis pós-tratamento.  
C) um teste qui-quadrado de independência comparando apenas o último mês de 2023 com o primeiro mês de 2024.  
D) a média aritmética simples e igualmente ponderada de todos os demais estados, independentemente de sua semelhança pré-tratamento.  
E) uma projeção puramente autoregressiva ARIMA(1,1,1) baseada apenas no passado do próprio estado tratado, descartando os demais estados.
---

### Questão 05 (Testes A/B, p-valor, Erros Tipo I/II e Poder)
Em um teste A/B conduzido em um portal de atendimento financeiro digital para avaliar se um novo fluxo reduz a taxa de abandono, o analista definiu nível de significância $\alpha = 5\%$, obteve $p\text{-valor} = 0{,}03$ e concluiu no relatório executivo: *"Há 97% de probabilidade de que o novo fluxo seja superior ao antigo e apenas 3% de chance de a hipótese nula ser verdadeira"*.

À luz da inferência estatística frequentista, a interpretação do analista está:

A) correta apenas se o poder estatístico do teste ($1 - \beta$) for exatamente igual a 0,03.  
B) correta, pois o $p$-valor representa exatamente a probabilidade condicional $P(H_0 \mid \text{dados})$.  
C) incorreta, pois o $p$-valor é a probabilidade de observar uma estatística de teste tão ou mais extrema que a obtida, **assumindo que a hipótese nula $H_0$ seja verdadeira** — e não a probabilidade de $H_0$ ser verdadeira.  
D) incorreta, pois com $p$-valor igual a 0,03 a um nível de significância de 5%, não se deve rejeitar a hipótese nula.  
E) incorreta apenas porque testes A/B não admitem nível de significância de 5%.
---

### Questão 06 (Análise de Sobrevivência — Censura e Kaplan-Meier)
Uma área de monitoramento de risco de crédito acompanha uma coorte de 10.000 financiamentos imobiliários durante 36 meses para modelar o "tempo até o primeiro atraso superior a 90 dias" (evento de interesse). Ao final dos 36 meses, 7.800 contratos permanecem adimplentes e 600 foram quitados antecipadamente antes de completar o período sem jamais atrasar.

Na Análise de Sobrevivência, esses dois grupos de contratos (adimplentes ao fim do estudo e quitados antecipadamente sem evento) configuram, respectivamente, observações com **censura à direita**, e o estimador não paramétrico clássico para a função de sobrevivência $S(t)$ nesse contexto é o **Kaplan-Meier**, sobre o qual é correto afirmar que:

A) pressupõe obrigatoriamente que o tempo até o evento siga uma distribuição exponencial com taxa de falha constante.  
B) incorpora as observações censuradas no conjunto em risco (*risk set*) até o momento exato da censura, atualizando a curva de sobrevivência em degraus nos instantes em que ocorrem os eventos observados.  
C) deve-se descartar todas as observações censuradas antes de calcular $S(t)$, evitando subestimar o risco de inadimplência.  
D) estima diretamente a razão de riscos (*hazard ratio*) ajustada simultaneamente para múltiplas covariáveis contínuas.  
E) produz uma curva estritamente crescente de 0 até 1 à medida que o tempo $t$ avança.
---

### Questão 07 (Modelo de Riscos Proporcionais de Cox)
Um analista ajustou um **modelo de riscos proporcionais de Cox** para estimar o tempo até a liquidação extrajudicial de instituições de pagamento em função de indicadores de liquidez e alavancagem. Para a covariável binária `alavancagem_critica` ($X = 1$ se crítica; $X = 0$ caso contrário), o coeficiente estimado foi $\hat{\beta} = \ln(2{,}5)$, estatisticamente significativo.

Com base nas propriedades do modelo de Cox, assinale a interpretação correta:

A) A probabilidade absoluta de liquidação é de 250% ao ano para instituições com alavancagem crítica.  
B) A violação do pressuposto de riscos proporcionais (verificável pelos resíduos de Schoenfeld) não afeta a interpretação de $\hat{\beta}$ como razão constante no tempo.  
C) O modelo de Cox exige especificar parametricamente a forma funcional da função de risco de base $h_0(t)$ (por exemplo, Weibull ou Log-normal) antes da estimação de $\beta$.  
D) Mantidas constantes as demais covariáveis, a taxa instantânea de risco (*hazard rate*) de liquidação para instituições com alavancagem crítica é estimada em 2,5 vezes a das demais, sob o pressuposto de que essa razão de riscos (*hazard ratio*) é constante ao longo do tempo.  
E) O tempo mediano de sobrevivência das instituições com alavancagem crítica é 2,5 vezes maior que o das demais.
---

### Questão 08 (Séries Temporais — Estacionariedade e Modelos ARIMA)
Ao modelar uma série mensal de volume de crédito corporativo, o analista identificou tendência linear crescente, variância crescente e forte padrão sazonal anual. O teste de Dickey-Fuller Aumentado (ADF) na série em nível apresentou $p$-valor de 0,68.

Assinale a conduta metodológica mais adequada antes de ajustar um modelo da família ARIMA/SARIMA:

A) Aplicar transformação estabilizadora de variância (ex.: logaritmo) e diferenciação (regular e/ou sazonal) até atingir estacionariedade, verificando a estrutura de defasagens por meio das funções de autocorrelação (ACF) e autocorrelação parcial (PACF) e validando se os resíduos se comportam como ruído branco.  
B) Substituir os valores de tendência pela média global da série sem aplicar diferenciação.  
C) Ajustar diretamente um ARMA(1,1) na série em nível, pois o $p$-valor de 0,68 no teste ADF confirma estacionariedade forte.  
D) Usar validação cruzada *k-fold* aleatória padrão (embaralhando os meses) para escolher as ordens $(p, d, q)$, garantindo ausência de vazamento temporal.  
E) Incluir 50 termos autorregressivos (AR) para forçar $R^2 = 1{,}0$ na amostra de treino.
---

### Questão 09 (Econometria — Dados em Painel e Pressupostos de Regressão)
Em um estudo econométrico com **dados em painel** de 150 instituições financeiras ao longo de 20 trimestres, há forte suspeita de que características não observáveis e constantes no tempo de cada banco (como cultura interna de risco e governança corporativa) estejam correlacionadas com os regressores incluídos no modelo.

Nesse cenário, o estimador mais adequado para evitar viés por variável omitida invariante no tempo — e o teste clássico utilizado para confrontá-lo com o modelo de efeitos aleatórios — são, respectivamente:

A) Mínimos Quadrados Empilhados (*Pooled OLS*) e teste de Shapiro-Wilk.  
B) Regressão Logística Multinomial e teste de Durbin-Watson.  
C) Efeitos Fixos (*Fixed Effects*) e teste de especificação de **Hausman**.  
D) Efeitos Aleatórios (*Random Effects*) e teste de Kolmogorov-Smirnov.  
E) Mínimos Quadrados Ponderados e teste de Levene.
---

### Questão 10 (Teoria de Valores Extremos — GEV e Pareto Generalizada / POT)
Para dimensionar perdas operacionais catastróficas e risco de cauda no Sistema Financeiro Nacional, uma equipe de gestão de riscos recorre à **Teoria de Valores Extremos (EVT)**, avaliando duas abordagens clássicas: máximos em blocos (*Block Maxima*) e excessos acima de um limiar (*Peaks Over Threshold — POT*).

Assinale a alternativa que associa corretamente cada abordagem à sua distribuição limite teórica e ao dilema clássico na escolha do limiar $u$ no método POT:

A) No método POT, quanto menor o limiar $u$, melhor é a aproximação assintótica da cauda pela Distribuição de Pareto Generalizada.  
B) A Teoria de Valores Extremos só se aplica a variáveis discretas limitadas ao intervalo $[0, 1]$.  
C) Ambos os métodos convergem para a distribuição $t$ de Student com 1 grau de liberdade, dispensando a escolha de limiar.  
D) *Block Maxima* converge para a Distribuição Normal; *POT* converge para a Distribuição de Poisson; escolher um limiar $u$ muito alto reduz a variância e aumenta o viés.  
E) *Block Maxima* converge para a **Distribuição Generalizada de Valores Extremos (GEV)**; os excessos acima de um limiar alto no método **POT** convergem para a **Distribuição Generalizada de Pareto (GPD)**; e a escolha do limiar $u$ envolve um compromisso viés-variância (limiar muito baixo introduz viés assintótico; limiar muito alto deixa poucos excessos e eleva a variância dos estimadores).
---

## Parte II — Questão Discursiva (Até 30 linhas | 20 pontos)

**Enunciado:**  
Em 2025, o Banco Central implementou uma nova norma de compartilhamento de dados no Open Finance voltada a reduzir o custo do crédito para pequenas e médias empresas (PMEs). Contudo, a adesão inicial foi obrigatória apenas para instituições de maior porte (acima de um limiar regulatório de ativos) e facultativa para as demais.  

Como Auditor de Inteligência de Dados designado para avaliar o impacto causal da medida e os riscos extremos associados à carteira, redija uma nota técnica respondendo objetivamente:
1. **Estratégia de inferência causal (8 pontos):** explique por que uma comparação simples de médias entre bancos aderentes e não aderentes gera estimativa viesada e proponha o uso de **Diferenças-em-Diferenças (DiD)** ou **Regressão Descontínua (RDD)**, detalhando as respectivas hipóteses de identificação e testes de validação/placebo.
2. **Modelagem de inadimplência ao longo do tempo (6 pontos):** justifique o uso de **Análise de Sobrevivência (Kaplan-Meier e modelo de Cox)** em vez de uma regressão logística simples para acompanhar contratos de crédito com censura à direita.
3. **Risco de cauda e comunicação de incertezas (6 pontos):** explique como a **Teoria de Valores Extremos (método POT / Pareto Generalizada)** complementa a análise de risco em eventos extremos e como comunicar intervalos de confiança, limitações metodológicas e incertezas à diretoria executiva.

---

## Parte III — Gabarito Comentado e Espelho da Discursiva

### Gabarito das Objetivas
| Questão | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Resposta** | **D** | **B** | **E** | **A** | **C** | **B** | **D** | **A** | **C** | **E** |

### Comentários
- **01 — D:** DiD não exige que os níveis iniciais sejam iguais (a diferença de nível constante é cancelada), mas sim que as **tendências** sejam paralelas na ausência do tratamento.
- **02 — B:** PSM só elimina viés por observáveis (ignorabilidade condicional). Se houver variável não observada correlacionada com adesão e resultado, o viés persiste.
- **03 — E:** Manipulação estratégica em torno do ponto de corte (bancos reduzindo ativos para escapar da regra) invalida o RDD e é detectada pelo teste de densidade de McCrary. Além disso, o RDD identifica um efeito **local** próximo ao limiar (baixa validade externa longe do corte).
- **04 — A:** O Controle Sintético cria uma combinação convexa (pesos $\ge 0$, soma = 1) de unidades doadoras para replicar a unidade tratada no período pré-intervenção.
- **05 — C:** Clássica pegadinha FGV de interpretação de $p$-valor! $p$-valor $= P(\text{dados tão ou mais extremos} \mid H_0)$, nunca $P(H_0 \mid \text{dados})$.
- **06 — B:** Kaplan-Meier não descarta censurados: eles permanecem no denominador (*risk set*) até a data da censura, aproveitando toda a informação disponível.
- **07 — D:** No modelo de Cox semiparamétrico, $\exp(\hat{\beta}) = \exp(\ln 2{,}5) = 2{,}5$ é a *hazard ratio* (razão entre taxas instantâneas de risco), assumida constante no tempo (riscos proporcionais), sem exigir forma paramétrica para $h_0(t)$.
- **08 — A:** No teste ADF, $H_0$ é presença de raiz unitária (não estacionariedade); $p = 0{,}68$ indica **não rejeição de $H_0$** (série não estacionária). Estabiliza-se variância (log), diferencia-se e diagnostica-se via ACF/PACF e resíduos ruído branco. Jamais se usa *k-fold* aleatório em séries temporais.
- **09 — C:** Quando efeitos individuais não observados invariantes no tempo correlacionam-se com os regressores, *Random Effects* e *Pooled OLS* são inconsistentes; usa-se **Efeitos Fixos**, confrontado com RE via **teste de Hausman**.
- **10 — E:** *Block Maxima* → GEV (Teorema de Fisher-Tippett-Gnedenko); *POT* → GPD (Teorema de Pickands-Balkema-de Haan), com trade-off clássico viés-variância na escolha do limiar $u$.

### Espelho de Correção da Discursiva (20 pontos)
- **Item 1 (8 pts):** Explicar viés de seleção (bancos maiores/diferentes aderem por características próprias correlacionadas ao custo do crédito) (2,0 pts); propor DiD (com hipótese de tendências paralelas + testes de pré-tendência/placebo temporal) **ou** RDD em torno do corte de ativos (continuidade sem manipulação estratégica + teste de McCrary e sensibilidade à *bandwidth*) (6,0 pts).
- **Item 2 (6 pts):** Explicar que regressão logística ignora o *tempo* até o evento e lida mal com contratos ainda ativos ou quitados antecipadamente (**censura à direita**) (2,5 pts); detalhar como Kaplan-Meier estima a curva de sobrevivência usando censurados até a data de saída e como o modelo de Cox estima *hazard ratios* ajustadas por covariáveis (3,5 pts).
- **Item 3 (6 pts):** Explicar que o método POT (Distribuição Generalizada de Pareto para excessos acima do limiar $u$) modela adequadamente caudas pesadas onde a suposição normal subestima perdas extremas, mencionando o trade-off na escolha de $u$ (3,5 pts); boas práticas de comunicação executiva: apresentar intervalos de confiança, distinguir correlação de causalidade, explicitar validade externa/local e sensibilidade a premissas (2,5 pts).
