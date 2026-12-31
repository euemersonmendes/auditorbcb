# Guia Teórico 06 — E5: Análise, Inteligência de Negócios e Visualização de Dados
**Peso na Prova:** 6 questões (6,7% da Objetiva) + Suporte a Discursiva Executiva  
**Tópicos Cobertos:** E5.01 a E5.05 do Edital Verticalizado

---

## 1. Análise Exploratória (EDA) e Pré-Tratamento (E5.01)

### 1.1 Mecanismos de Dados Ausentes (Rubin — Cobrança Recorrente)
- **MCAR (*Missing Completely At Random*):** probabilidade de ausência independe tanto de valores observados quanto de não observados (ex.: falha aleatória de sensor). Remoção (*listwise*) não gera viés, apenas reduz $n$.
- **MAR (*Missing At Random*):** probabilidade de ausência depende **apenas de variáveis observadas** no dataset (ex.: clientes jovens deixam renda em branco com mais frequência, mas dentro da faixa etária não depende da renda). Imputação múltipla / condicional funciona bem!
- **MNAR (*Missing Not At Random*):** probabilidade de ausência depende do **próprio valor não observado** (ex.: pessoas com renda altíssima ou dívida grave omitem o dado). Imputação simples gera viés — exige modelar o mecanismo ou indicador explícito de ausência.

### 1.2 Outliers, Inválidos, Duplicados e Escalonamento
- **Detecção de Outliers:** Regra de Tukey ($< Q_1 - 1{,}5\cdot\text{IQR}$ ou $> Q_3 + 1{,}5\cdot\text{IQR}$), Z-score ($|z|>3$, sensível à própria contaminação), Isolation Forest / DBSCAN. **Regra FGV:** nunca excluir *outlier* automaticamente sem investigar se é erro de digitação/sistema ou um fenômeno financeiro real (ex.: fraude de alto valor)!
- **Normalização vs. Padronização:**
  - *Min-Max* ($x' = \frac{x - \min}{\max - \min}$): comprime para $[0, 1]$, **muito sensível a *outliers***.
  - *Z-score (Standardization)* ($z = \frac{x - \mu}{\sigma}$): média 0 e DP 1.
  - *RobustScaler* ($\frac{x - \text{Mediana}}{\text{IQR}}$): ideal na presença de *outliers* severos.

---

## 2. Hipóteses Analíticas e Construção de KPIs (E5.02)
- **6 Dimensões de Indicadores no Setor Público (3 Es + 3 Is):**
  - **Eficiência:** relação insumos/custos por entrega (fazer com menor recurso — ex.: custo por inspeção).
  - **Eficácia:** grau de cumprimento de metas/entregas previstas (entregar o prometido — ex.: % do plano anual de fiscalização concluído).
  - **Efetividade:** impacto real, transformador e sustentável gerado na sociedade/sistema financeiro (ex.: redução sistêmica de fraudes ou melhora de solidez).
  - **Economicidade:** minimização de custos mantendo padrão de qualidade na aquisição de insumos.
  - **Execução / Processo:** acompanhamento operacional das etapas intermediárias.
  - **Resultado / Risco:** indicadores de *KRIs* (*Key Risk Indicators* — alertas antecipados de liquidez, concentração, inadimplência) vs. *KPIs* (*Key Performance Indicators*).
- **Validação de KPIs:** critério **SMART** (Específico, Mensurável, Atingível, Relevante, Temporal), definição inequívoca no glossário (numerador, denominador, periodicidade, fonte), prevenção contra **Lei de Goodhart** (*"Quando uma medida se torna meta, ela deixa de ser uma boa medida"*).

---

## 3. Percepção Visual, Gráficos, Acessibilidade e Distorções (E5.03)
- **Hierarquia Perceptiva (Cleveland & McGill — do mais preciso ao menos preciso):**
  1. Posição ao longo de escala comum (dispersão, barras alinhadas) → **mais precisa**;
  2. Comprimento (barras);
  3. Inclinação / Ângulo (linhas, pizza);
  4. Área (bolhas, treemap);
  5. Saturação / Tonalidade de cor (mapas coropléticos) → **menos precisa** para comparar magnitudes exatas!
- **Seleção Correta de Gráficos:**
  - *Evolução temporal contínua:* **Gráfico de linhas** (nunca barras descontínuas para séries longas).
  - *Comparação de categorias:* **Barras horizontais** (facilitam leitura de rótulos longos).
  - *Distribuição de 1 variável:* **Histograma** / Densidade; *Comparação de distribuições entre grupos:* **Boxplot** / Violino.
  - *Relação entre 2 variáveis contínuas:* **Dispersão (*Scatter Plot*)** (ou *Bubble* para 3ª dimensão).
  - *Composição:* **Barras empilhadas** (ou pizza/rosca **apenas** com 2–4 categorias bem distintas e nunca em 3D!).
  - *Geográfica:* **Mapa coroplético** (normalizado por taxa/per capita — nunca totais absolutos em regiões de tamanhos populacionais díspares!) ou mapa de pontos proporcionais.
- **Prevenção de Distorções (Pegadinha Clássica):**
  - **NUNCA truncar o eixo Y em gráficos de barras** (a barra codifica magnitude pelo comprimento a partir de **zero**; truncar exagera pequenas diferenças!). Em gráficos de *linhas*, o foco é variação/tendência, podendo ter faixa ajustada se claramente sinalizado.
  - Evitar **eixos Y duplos** com escalas manipuladas que sugerem correlação falsa.
  - Eliminar *chartjunk* (efeitos 3D, sombras, grades pesadas, excesso de legendas).
- **Acessibilidade Visual:** paletas seguras para daltonismo (*colorblind-safe*, ex.: azul/laranja em vez de vermelho/verde isolados), razão de contraste WCAG adequada, **codificação redundante** (ícones, formas, rótulos diretos além da cor) e texto alternativo.

---

## 4. Business Intelligence, Power BI e Linguagem DAX (E5.04)

### 4.1 Modelagem Semântica no Power BI
- **Padrão Ouro:** **Esquema Estrela** (`fFatos` no centro + `dDimensoes` ao redor) com relacionamentos **`1:*`** e direção de filtro **única** (Dimensão → Fato).
- Evitar **tabelão único (*flat table*)** (infla modelo e duplica dimensões) e evitar **filtros bidirecionais** desnecessários (geram ambiguidade e queda severa de performance no motor VertiPaq).
- Sempre criar uma **Tabela Calendário dedicada (`dCalendario`)** marcada como tabela de datas para habilitar inteligência temporal.

### 4.2 Coluna Calculada vs. Medida DAX (Diferença Cobrada na Prova!)

| Critério | Coluna Calculada | Medida (Measure) |
| :--- | :--- | :--- |
| **Quando é avaliada?** | Na **atualização (refresh)** dos dados | **Em tempo de consulta**, ao interagir com filtros/visuais |
| **Contexto padrão** | **Contexto de Linha** | **Contexto de Filtro** |
| **Consumo de recursos** | Ocupa **RAM e espaço em disco** (VertiPaq) | Quase **zero espaço**, usa CPU no cálculo dinâmico |
| **Quando usar?** | Categorizações para usar em eixos/segmentadores (*slicers*) | **Quase tudo:** somas, razões (`Inadimplência %`), KPIs dinâmicos |

### 4.3 Fórmulas DAX Essenciais para Marcar na Prova
- **Divisão segura:** `DIVIDE([Numerador], [Denominador], 0)` (evita divisão por zero).
- **`CALCULATE(<expressao>, <filtros...>):**` a função mais importante do DAX — **modifica o contexto de filtro** e realiza **transição de contexto** (converte contexto de linha em contexto de filtro).
- **Modificadores de Filtro:**
  - `ALL(dBanco[UF])`: remove filtros apenas de `UF` mantendo os demais filtros ativos.
  - `ALLEXCEPT(dBanco, dBanco[Segmento])`: remove todos os filtros da tabela `dBanco`, **exceto** `Segmento`.
  - `REMOVEFILTERS(...)`: equivalente explícito moderno ao `ALL` quando usado como modificador de filtro em `CALCULATE`.
  - `KEEPFILTERS(...)`: faz interseção com o filtro externo em vez de sobrescrevê-lo.
  - `USERELATIONSHIP(f[dt_liq], dCal[data])`: ativa relacionamento inativo dentro da medida.
  - `RELATED(dBanco[Nome])`: traz valor do lado "1" para o lado "N" (em contexto de linha); `RELATEDTABLE(...)`: retorna tabela do lado "N" para o lado "1".
- **Inteligência Temporal:** `TOTALYTD(...)`, `SAMEPERIODLASTYEAR(dCal[Data])`, `DATEADD(dCal[Data], -1, MONTH)`.
- **Iteradores (`SUMX`, `AVERAGEX`, `FILTER`):** funções com `X` avaliam uma expressão linha a linha sobre uma tabela e depois agregam (cuidado com `FILTER(Tabela, ...)` sobre tabela fato gigante — prefira filtrar colunas específicas!).

### 4.4 Níveis de Painéis (Operacional, Tático, Estratégico) e Storytelling (E5.05)
- **Operacional:** tempo real / intradiário, alto detalhe transacional, alertas imediatos (ex.: fila de transações suspeitas no Pix agora).
- **Tático:** semanal/mensal, análise comparativa por departamento/segmento, investigação de desvios (drill-through/drill-down).
- **Estratégico:** trimestral/anual, poucos KPIs de alto nível alinhados a metas da diretoria, tendências macro e KRIs sistêmicos.
- **Storytelling com Dados:** definir **contexto** (quem decide e qual ação tomar) → aplicar **hierarquia visual** (título-conclusão em vez de título descritivo genérico, uso estratégico de cor de destaque para guiar o olhar) → **comunicar riscos, limitações e incertezas** (intervalos de confiança, defasagem da base, cobertura parcial) com transparência para públicos técnicos e executivos.
