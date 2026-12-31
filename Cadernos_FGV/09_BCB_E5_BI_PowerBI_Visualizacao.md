# Caderno 09 — `09_BCB_E5_BI_PowerBI_Visualizacao`
## Módulo II (E5): Análise, Inteligência de Negócios e Visualização de Dados (6 questões na prova | Meta: 12q/semana)
**Filtro de referência:** Banca FGV | 2022–2026 | Nível Superior (TCU, CGU, CVM, STN, SEFAZ, TCEs) + Cebraspe/FCC (DAX e Acessibilidade Visual)  
**Formato:** 10 Questões Objetivas inéditas estilo FGV + 1 Questão Discursiva (até 30 linhas / 20 pontos)  
**Instrução:** Resolva todas antes de consultar o gabarito comentado ao final.

---

## Parte I — Questões Objetivas

### Questão 01 (Análise Exploratória — Tratamento de Outliers e Ausentes)
Durante a análise exploratória (EDA) da variável `renda_mensal` de clientes bancários, o analista observou forte assimetria à direita e 3% de valores ausentes (`NA`), cuja ocorrência depende da faixa etária observada do cliente (mas não do próprio valor não observado da renda).

Nesse contexto, o mecanismo de dados ausentes e uma medida robusta de tendência central/dispersão adequada para descrever essa distribuição assimétrica são, respectivamente:

A) MAR (*Missing At Random*); mediana e amplitude interquartil (IQR).  
B) Exclusão obrigatória de toda a coluna `renda_mensal`; moda apenas.  
C) MCAR (*Missing Completely At Random*); média aritmética e desvio padrão.  
D) Imputação de todos os `NA` por zero; amplitude total (máx − mín).  
E) MNAR (*Missing Not At Random*); média aritmética e variância.
---

### Questão 02 (Normalização vs. Padronização)
Ao preparar variáveis numéricas com escalas muito distintas (ex.: `idade` de 18 a 80 e `patrimonio` de R$ 1.000 a R$ 500 milhões com *outliers* extremos) para algoritmos baseados em distância, a diferença correta entre **normalização Min-Max** e **padronização Z-score** é:

A) nenhuma delas é necessária para k-NN, SVM ou PCA.  
B) a normalização Min-Max transforma os dados para média 0 e desvio padrão 1, sendo totalmente imune a *outliers*.  
C) a padronização Z-score restringe obrigatoriamente todos os valores ao intervalo $[0, 1]$.  
D) ambas alteram a forma da distribuição para uma Normal perfeita.  
E) a normalização Min-Max reescala os valores para um intervalo fixo (geralmente $[0, 1]$), sendo muito sensível a *outliers* extremos que comprimem a maioria dos dados; já a padronização Z-score centraliza na média zero e escala pelo desvio padrão (podendo-se usar mediana e IQR — *RobustScaler* — quando há *outliers* severos).
---

### Questão 03 (Indicadores e KPIs — Eficácia, Eficiência e Efetividade)
No setor público e na supervisão bancária, a diferenciação correta entre os três clássicos critérios de avaliação de desempenho (**eficiência**, **eficácia** e **efetividade**) é:

A) eficiência mede o impacto final na sociedade; eficácia mede o custo por hora trabalhada; efetividade mede o cumprimento do cronograma.  
B) eficiência independe dos custos ou tempo empregados no processo.  
C) eficácia e efetividade são sinônimos exatos de produtividade financeira.  
D) efetividade avalia exclusivamente a quantidade de relatórios produzidos internamente.  
E) **eficiência** relaciona os recursos/insumos consumidos aos produtos gerados (fazer bem/com menor custo); **eficácia** mede o grau de atingimento das metas e entregas previstas; e **efetividade** mede o impacto real e sustentável gerado na sociedade ou no sistema financeiro.
---

### Questão 04 (Percepção Visual e Prevenção de Distorções)
Um analista apresentou à diretoria um gráfico de barras verticais comparando a inadimplência de quatro bancos (3,1%, 3,3%, 3,4% e 3,6%), mas **truncou o eixo vertical (Y) iniciando em 3,0%** em vez de 0%.

O principal problema perceptivo provocado por essa escolha visual é:

A) tornar as barras impossíveis de ordenar alfabeticamente.  
B) violar exclusivamente o padrão de cores da marca, sem afetar a interpretação quantitativa.  
C) distorcer drasticamente a percepção visual das proporções, pois em gráficos de barras o cérebro humano codifica a magnitude pelo **comprimento da barra a partir da linha de base zero**, fazendo uma diferença de 0,5 ponto percentual parecer seis vezes maior.  
D) reduzir o erro de leitura em comparação a um gráfico de linhas.  
E) melhorar a acessibilidade para pessoas com daltonismo.
---

### Questão 05 (Escolha Adequada de Gráficos)
Associe corretamente o objetivo analítico ao tipo de visualização mais adequado:
1. Mostrar a evolução de um indicador ao longo do tempo (série temporal contínua)
2. Comparar a distribuição, mediana, quartis e *outliers* entre 5 segmentos bancários
3. Avaliar a relação entre duas variáveis numéricas contínuas (ex.: alavancagem vs. retorno)
4. Exibir participação de 3 categorias que somam 100%

A) (1) Gráfico de linhas; (2) Boxplot (ou violino); (3) Gráfico de dispersão (*scatter plot*); (4) Barras horizontais/empilhadas (ou pizza apenas com poucas categorias bem distintas).  
B) (1) Pizza; (2) Linhas; (3) Barras empilhadas; (4) Dispersão.  
C) (1) Dispersão sem eixo temporal; (2) Rosca; (3) Linhas; (4) Histograma.  
D) (1) Radar com 20 eixos; (2) Pizza; (3) Barras; (4) Boxplot.  
E) (1) Pizza 3D; (2) Pizza; (3) Pizza; (4) Dispersão.
---

### Questão 06 (Power BI — Modelagem e Relacionamentos)
Em um modelo semântico do **Power BI** construído para análise de supervisão financeira:

A) recomenda-se importar todas as tabelas em um único tabelão desnormalizado (*flat table*) com dezenas de milhões de linhas e usar relacionamentos muitos-para-muitos bidirecionais em todas as tabelas.  
B) recomenda-se modelagem em **esquema Estrela** (tabela fato no centro e dimensões ao redor com relacionamentos um-para-muitos `1:*` e filtro unidirecional da dimensão para a fato), evitando filtros bidirecionais desnecessários que geram ambiguidade e degradação de desempenho.  
C) relacionamentos inativos não podem ser ativados em medidas DAX.  
D) colunas calculadas consomem menos memória RAM que medidas DAX, pois são recalculadas apenas no momento da interação visual.  
E) o Power BI não permite criar tabela calendário dedicada (`dCalendario`).
---

### Questão 07 (Power BI — Medidas DAX vs. Colunas Calculadas)
Sobre a diferença técnica entre **Colunas Calculadas** e **Medidas** em DAX no Power BI:

A) medidas não podem utilizar a função `CALCULATE()`.  
B) colunas calculadas sempre produzem resultados dinâmicos conforme o usuário altera um segmentador (*slicer*) na tela.  
C) razões como `Inadimplência % = SUM(Atraso) / SUM(Carteira)` devem ser criadas como coluna calculada com soma simples no visual.  
D) colunas calculadas são computadas linha a linha no contexto de linha durante a atualização do modelo (ocupando RAM/tamanho do arquivo), enquanto **medidas** são avaliadas sob demanda no contexto de filtro da consulta/visual, sendo ideais para agregações, razões e KPIs dinâmicos.  
E) colunas calculadas são avaliadas dinamicamente apenas no contexto de filtro do visual e não ocupam memória no modelo.
---

### Questão 08 (Power BI — Linguagem DAX e Contexto de Filtro)
No Power BI, um analista precisa criar uma medida DAX que calcule o total de operações de crédito de um banco **ignorando** o filtro aplicado pelo usuário no segmentador da coluna `dBanco[UF]`, mas mantendo os demais filtros do relatório (como ano e segmento).

A expressão DAX que realiza corretamente essa modificação de contexto de filtro é:

A) `AVERAGE(dBanco[UF])`  
B) `CALCULATE(SUM(fCredito[Valor]), ALL(dBanco[UF]))`  
C) `RELATED(fCredito[Valor])`  
D) `FILTER(dBanco, dBanco[UF] = "SP")`  
E) `SUM(fCredito[Valor])`
---

### Questão 09 (Acessibilidade em Visualização de Dados)
Para garantir acessibilidade visual em painéis executivos e relatórios públicos do Banco Central:

A) deve-se usar exclusivamente a combinação vermelho e verde para codificar status positivo e negativo, sem rótulos ou ícones auxiliares.  
B) deve-se utilizar fontes decorativas menores que 7pt em tabelas densas.  
C) deve-se remover todos os títulos, subtítulos e legendas para economizar espaço.  
D) deve-se adotar paletas seguras para daltonismo (*colorblind-safe*, ex.: azul/laranja), manter contraste adequado entre texto e fundo, usar codificação redundante (ícones, padrões ou rótulos diretos além da cor) e evitar sobrecarga visual (*chartjunk*).  
E) gráficos 3D inclinados aumentam a precisão de leitura para usuários com baixa visão.
---

### Questão 10 (Níveis de Painéis e Storytelling com Dados)
Ao projetar painéis para diferentes públicos (operacional, tático e estratégico) e aplicar *storytelling* com dados para a diretoria executiva:

A) um painel estratégico deve exibir cada transação individual em tempo real com 40 filtros técnicos.  
B) no *storytelling* executivo, incertezas estatísticas e intervalos de confiança devem ser ocultados para transmitir convicção absoluta.  
C) painéis **estratégicos** concentram-se em KPIs de alto nível, tendências e alinhamento a metas institucionais; painéis **táticos** apoiam gestores no acompanhamento departamental/comparativo; painéis **operacionais** monitoram processos de curto prazo/tempo real; e o *storytelling* eficaz combina contexto, narrativa clara, destaque visual e explicitação honesta de limitações e incertezas.  
D) a avaliação crítica de um produto analítico limita-se à estética das cores, sem verificar a definição dos indicadores.  
E) painéis operacionais são atualizados apenas anualmente.
---

## Parte II — Questão Discursiva (Até 30 linhas | 20 pontos)

**Enunciado:**  
A diretoria de supervisão do BCB solicitou a criação de um painel gerencial em **Power BI** para monitorar a evolução da inadimplência, liquidez e reclamações das instituições financeiras. O protótipo atual foi construído sobre uma única tabela plana lenta, apresenta gráficos de barras com eixo Y truncado, usa apenas vermelho/verde sem contraste e não diferencia indicadores de esforço interno de impacto sistêmico.

Como Auditor de Inteligência de Dados, elabore um parecer técnico propondo a reformulação do produto analítico:
1. **Arquitetura e modelagem no Power BI (7 pontos):** indique como reestruturar o modelo em esquema Estrela, o papel de uma tabela calendário, o uso de medidas DAX (vs. colunas calculadas) e a eliminação de relacionamentos ambíguos.
2. **Qualidade visual, percepção e acessibilidade (7 pontos):** aponte as distorções do protótipo atual (eixo truncado, codificação por cor) e defina diretrizes de design, escolha de gráficos e acessibilidade para evitar interpretações equivocadas.
3. **KPIs e comunicação executiva (6 pontos):** estruture um conjunto equilibrado de indicadores (eficácia, eficiência, efetividade e risco) e explique como comunicar incertezas, limitações de dados e *storytelling* adequado ao público executivo.

---

## Parte III — Gabarito Comentado e Espelho da Discursiva

| Questão | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Resposta** | **A** | **E** | **E** | **C** | **A** | **B** | **D** | **B** | **D** | **C** |

- **01 — A:** Dependência de outra variável observada = MAR; distribuições fortemente assimétricas exigem mediana e IQR.
- **02 — E:** Min-Max comprime dados diante de *outliers*; Z-score usa média/DP (e *RobustScaler* usa mediana/IQR).
- **03 — E:** Eficiência (insumos/custos), Eficácia (metas/entregas), Efetividade (impacto final).
- **04 — C:** Gráficos de barras exigem linha de base em zero para não distorcer a percepção proporcional.
- **05 — A:** Escolha correta de gráficos por tarefa analítica (linhas para tempo, boxplot para distribuição, dispersão para correlação, barras/pizza parcimoniosa para composição).
- **06 — B:** Esquema Estrela + `1:*` unidirecional é o padrão recomendado pela Microsoft no Power BI.
- **07 — D:** Coluna calculada = contexto de linha + consome RAM no refresh; Medida = contexto de filtro + cálculo dinâmico na consulta.
- **08 — B:** `CALCULATE` modifica o contexto de filtro e `ALL(dBanco[UF])` remove o filtro apenas da coluna `UF`.
- **09 — D:** Paleta *colorblind-safe*, contraste adequado e codificação redundante (ícones/rótulos).
- **10 — C:** Distinção exata entre painéis estratégicos, táticos e operacionais + *storytelling* transparente com incertezas.

### Espelho da Discursiva (20 pontos)
- **Item 1 (7 pts):** Migração da tabela plana para esquema Estrela (fatos + dimensões como `dInstituicao`, `dCalendario`, `dSegmento`) com relacionamentos `1:*` unidirecionais (4 pts); substituição de colunas calculadas pesadas por medidas DAX dinâmicas (ex.: `DIVIDE`, `CALCULATE`, inteligência temporal) (3 pts).
- **Item 2 (7 pts):** Correção do eixo Y para iniciar em zero nos gráficos de barras (2,5 pts); substituição de vermelho/verde por paleta acessível para daltonismo + rótulos/ícones redundantes e contraste (2,5 pts); escolha de gráficos adequados (linhas para tendências, dispersão/boxplot para comparação) e redução de ruído visual (2 pts).
- **Item 3 (6 pts):** Segregação de KPIs em eficiência (custo/tempo de inspeção), eficácia (cumprimento do plano anual), efetividade (estabilidade/redução de reclamações) e risco (liquidez/inadimplência) (3,5 pts); *storytelling* executivo com contexto, hierarquia visual e notas explícitas sobre lacunas, defasagens e incertezas dos dados (2,5 pts).
