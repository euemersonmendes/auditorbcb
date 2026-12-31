# Guia de Montagem de Cadernos de Questões — FGV
## Concurso Banco Central do Brasil (Edital nº 01/2026) | Auditor — Perfil 3: Inteligência de Dados

**Prova:** 11/04/2027 (Objetiva: 90q manhã | Discursiva: 2 questões de 30 linhas tarde)  
**Planilha complementar nesta pasta:** `BCB_2026_Auditor_Inteligencia_Dados_Plano_Estudos.xlsx`

---

## 1. DNA da Banca FGV: o que define a aprovação

1. **Enunciados situacionais e baixíssima anulação:** Mesmo em questões objetivas de Dados, Estatística, LGPD e Lei 8.112/90, a FGV descreve um caso operacional concreto. Além disso, a taxa de anulação nos gabaritos definitivos (2024–2026) ficou entre **0 e 2 questões por prova** — leia a literalidade numérica do enunciado sem contar com recursos.
2. **Português como divisor de águas (10 questões — Perfil 2026):** No levantamento de 2026, **Semântica (15,44%)**, **Morfologia (14,68%)** e **Interpretação (13,92%)** respondem por ~44% da prova, com retorno de **Ortografia (6,58%)** ao Top 10 e peso firme em Coesão/Reescrita (~15,4%) — faça 100% FGV sem misturar bancas.
3. **Código literal, versões exatas e defaults de APIs:** Em Python (`Keras 3.0`, `PyTorch`, `scikit-learn 1.7`, `pandas`, `NumPy`, `NLTK 3.8`), `R` (`dplyr`) e `SQL`, a FGV fixa versões e cobra comportamentos padrão reais (`Dense` linear, `ddof=1` vs. `ddof=0`, `na.rm=FALSE`, `eval()`, NLTK *case-sensitive* — detalhados no [Caderno 04](file:///Users/emersonmendes/Desktop/BCB/Cadernos_Ineditos_FGV/04_Caderno_FGV_Defaults_Python_R_e_Espelho_CVM_ALEGO_DATAPREV.md)).
4. **Provas-espelho obrigatórias + Temas de fronteira:** Resolva na íntegra **CVM 2024 (Perfil 7)**, **ALEGO 2026 (Ciência de Dados)** e **DATAPREV 2026 (Inteligência da Informação)**. Para temas de fronteira com baixo acervo FGV (**LLMs, RAG, Agentes, Guardrails, Data Mesh, Lakehouse, Inferência Causal e Valores Extremos**), use os 4 `Cadernos_Ineditos_FGV/` e o Plano B abaixo.

---

## 2. Configuração dos 12 Cadernos Disciplinares (Tec Concursos / QConcursos / Gran)

**Regras globais para todos os filtros:**
- Marcar **Excluir questões anuladas** e **Excluir desatualizadas**.
- Nível: **Superior**.
- Criar um **13º caderno obrigatório**: `00_BCB_Caderno_de_Erros_FGV` (alimentado toda semana com questões erradas ou acertadas por chute, revisado aos sábados).

### Módulo I — Conhecimentos Gerais (30 questões | corte mínimo: 15 acertos)

#### Caderno 01 — `01_BCB_Portugues_FGV_AltoNivel` (10 questões na prova | Meta: 30q/sem)
- **Filtro principal:** Banca FGV | Anos: 2022–2026 | Nível Superior.
- **Provas-alvo:** TCU, CGU, RFB, Senado, Câmara, CVM 2024, STN 2024, ALEGO 2026, DATAPREV 2026, SEFAZ.
- **Plano B:** **Não misturar bancas.** Faça 100% FGV.
- **Foco FGV 2026:** **Semântica (15,4%)**, **Morfologia — palavra "se", preposições e modos verbais (14,7%)**, **Interpretação (13,9%)**, Reescrita/Coesão (15,4%) e **Ortografia (6,6%)**.

#### Caderno 02 — `02_BCB_Ingles_FGV_EconomiaTI` (8 questões na prova | Meta: 15q/sem)
- **Filtro principal:** Banca FGV | Anos: 2021–2026 | Áreas: Fiscal, Controle, Bancária, Econômica e TI.
- **Provas-alvo:** RFB, CVM, STN, BNDES, SEFAZ, Senado, TCEs.
- **Plano B:** Complementar com Cesgranrio (Bacen/BNDES/BB) e Cebraspe (2022–2026) em textos econômicos/financeiros.
- **Foco FGV:** Textos autênticos (The Economist, Financial Times, BIS), sinônimos em contexto e inferências sutis.

#### Caderno 03 — `03_BCB_RLM_FGV_Exatas` (6 questões na prova | Meta: 15q/sem)
- **Filtro principal:** Banca FGV | Anos: 2022–2026 | Áreas: Fiscal, Controle e TI.
- **Provas-alvo:** RFB, CGU, TCU, CVM, STN, SEFAZ.
- **Plano B:** Manter 100% FGV (acervo farto).
- **Foco FGV:** Lógica proposicional (equivalências/negações), análise combinatória ligada à probabilidade, porcentagem/juros e problemas com enunciados longos.

#### Caderno 04 — `04_BCB_Legislacao_Etica_FGV` (6 questões na prova | Meta: 15q/sem)
- **Filtro principal:** Banca FGV | **Anos: 2022–2026** (obrigatório pós-reforma da Lei 14.230/2021 na Improbidade).
- **Provas-alvo:** TCU, CGU, RFB, CVM, STN, CNU 2025, TCE-PE 2026, Tribunais Federais e MP.
- **Plano B:** Complementar com Cebraspe pós-2022 apenas para Lei Anticorrupção (12.846/2013) se o filtro ficar curto.
- **Foco FGV:** Casos concretos ("Sociedade Alfa/Beta") de conclusão certa + fundamento errado; PAD na Lei 8.112/90; art. 17 e dolo na Lei 8.429/92; arts. 5º/6º e leniência na Lei 12.846/13; cruzamento **LAI (art. 31) × LGPD**.

---

### Módulo II — Conhecimentos Específicos (60 questões | corte mínimo: 30 acertos + 100% da Discursiva)

#### Caderno 05 — `05_BCB_E1_Arquitetura_BD_SQL` (10 questões na prova | Meta: 25q/sem)
- **Filtro principal:** Banca FGV | Anos: 2021–2026 | Área: TI / Dados.
- **Provas-alvo:** TCU (TI), CGU (TI), CVM (Ciência de Dados), STN, RFB, SEFAZ-MG/ES, Câmara, Senado.
- **Plano B:** Para **Data Mesh** e **Lakehouse**, adicionar Cebraspe (2023–2026) e Cesgranrio (Petrobras/BNDES/BB).
- **Foco FGV:** Consultas SQL reais (CTEs, window functions, junções), modelagem dimensional (esquema estrela, SCD), ACID/isolamento, índices e bancos NoSQL.

#### Caderno 06 — `06_BCB_E2_Python_R_EngSoftware` (6 questões na prova | Meta: 15q/sem)
- **Filtro principal:** Banca FGV | Anos: 2021–2026 | Área: TI / Ciência de Dados.
- **Provas-alvo:** **CVM 2024**, **ALEGO 2026**, **DATAPREV 2026**, **TCE-PE 2026**, TCU, CGU, Senado.
- **Plano B:** Para **R** (`tidyverse`, `data.table`, `Shiny`, `tidymodels`) e **Docker/Kubernetes/CI-CD**, somar Cebraspe (2022–2026) e Cesgranrio + [Caderno 04 (Defaults Python/R)](file:///Users/emersonmendes/Desktop/BCB/Cadernos_Ineditos_FGV/04_Caderno_FGV_Defaults_Python_R_e_Espelho_CVM_ALEGO_DATAPREV.md).
- **Foco FGV:** Leitura de saída literal de Python (`pandas ddof=1` vs. `NumPy ddof=0`, `predict(X)` → `[1]`), equivalência `dplyr::group_by()+summarise()` vs. `pandas.groupby()`, complexidade, Git e testes.

#### Caderno 07 — `07_BCB_E3_Engenharia_BigData` (8 questões na prova | Meta: 20q/sem)
- **Filtro principal:** Banca FGV | Anos: 2021–2026 | Área: TI / Engenharia de Dados.
- **Provas-alvo:** TCU, CGU, CVM, STN, SEFAZ-MG/AM, Câmara, Senado.
- **Plano B:** Para **Apache Airflow, Kafka, DataOps e Apache Spark** (shuffle, lazy evaluation), complementar com Cebraspe (2023–2026) e Cesgranrio (Petrobras/BNDES).
- **Foco FGV:** Decisões arquiteturais (ETL vs ELT, batch vs streaming), formatos (Parquet/JSON/XML), observabilidade, idempotência e serviços analíticos em nuvem.

#### Caderno 08 — `08_BCB_E4_Estatistica_Econometria` (10 questões na prova | Meta: 25q/sem)
- **Filtro principal:** Banca FGV | Anos: 2020–2026 | Cargos: Estatístico, Economista, Auditor, Cientista de Dados.
- **Provas-alvo:** CVM, STN, RFB, Bacen, BNDES, SEFAZ, IBGE (nível superior), IPEA.
- **Plano B:** Para **Inferência Causal** (PSM, DiD, RDD, Controle Sintético), **Sobrevivência** (Kaplan-Meier/Cox) e **Teoria de Valores Extremos** (GEV/Pareto), somar Cebraspe (Bacen 2024/IPEA) e questões da ANPEC.
- **Foco FGV:** Interpretação rigorosa de p-valor e poder estatístico, pressupostos de regressão/painel, estacionariedade ARIMA e identificação causal.

#### Caderno 09 — `09_BCB_E5_BI_PowerBI_Visualizacao` (6 questões na prova | Meta: 12q/sem)
- **Filtro principal:** Banca FGV | Anos: 2022–2026 | Área: TI / Dados / Controle.
- **Provas-alvo:** TCU, CGU, **CVM 2024**, **ALEGO 2026**, STN, SEFAZ, TCEs.
- **Plano B:** Para funções **DAX** (`CALCULATE`, `ALL`, `FILTER`, `RELATED`) e acessibilidade em visualização, complementar com Cebraspe e FCC (2023–2026).
- **Foco FGV:** Operações **OLAP clássicas** (`Slice`, `Dice`, `Pivot`, `Roll-up`, `Drill-down`), **Power BI REST APIs / Embedded**, escolha gráfica sem distorção e KPIs (3 Es).

#### Caderno 10 — `10_BCB_E6_ML_DeepLearning_GenAI` (8 questões na prova | Meta: 20q/sem)
- **Filtro principal:** Banca FGV | Anos: 2022–2026 | Área: Ciência de Dados / TI.
- **Provas-alvo:** **CVM 2024**, **ALEGO 2026**, **DATAPREV 2026**, **CNU 2025 (Bloco 3)**, TCU, CGU, STN.
- **Plano B (crítico):** Para **LLMs, RAG, Agentes, Guardrails** e defaults de frameworks, somar Cebraspe/Cesgranrio (2024–2026) + [Caderno 01 (LLMs/RAG)](file:///Users/emersonmendes/Desktop/BCB/Cadernos_Ineditos_FGV/01_Caderno_FGV_LLMs_RAG_Agentes_IA_Responsavel.md) + [Caderno 04 (Defaults/Espelho)](file:///Users/emersonmendes/Desktop/BCB/Cadernos_Ineditos_FGV/04_Caderno_FGV_Defaults_Python_R_e_Espelho_CVM_ALEGO_DATAPREV.md).
- **Foco FGV:** `IsolationForest`, Keras (`Dense` linear default), PyTorch (`nn.Module`, `Dropout`/`eval()`, `CrossEntropyLoss`), tokenização `BPE`/`WordPiece`, risco de remover `"não"` em NLTK/Transformers, ruído out-of-range vs. drift e métricas (PR-AUC).

#### Caderno 11 — `11_BCB_E7_Governanca_LGPD_Seguranca` (6 questões na prova | Meta: 15q/sem)
- **Filtro principal:** Banca FGV | Anos: 2022–2026 | Área: TI / Direito Digital / Controle.
- **Provas-alvo:** **CVM 2024**, **TJ-RR 2024**, TCU, CGU, STN, ANPD, TSE/TRFs, SEFAZ.
- **Plano B:** Para **Governança de IA** e **Avaliação de Impacto Algorítmico**, somar Cebraspe (2024–2026) e provas da ANPD.
- **Foco FGV:** **Pseudonimização vs. Privacidade Diferencial** contra ataques de vinculação com bases externas, cruzamento **LAI (art. 31) × LGPD (arts. 23–30)**, dimensões da qualidade (**Validade**, DAMA-DMBOK), RBAC/ABAC e Zero Trust.

#### Caderno 12 — `12_BCB_E8_Decisao_SetorPublico` (6 questões na prova | Meta: 12q/sem)
- **Filtro principal:** Banca FGV | Anos: 2021–2026 | Área: Gestão Pública / Controle / Engenharia.
- **Provas-alvo:** TCU, CGU, STN, CNU (Políticas Públicas/Gestão), EPPGG, SEFAZ.
- **Plano B:** Para **Pesquisa Operacional** e **Análise Multicritério**, incluir Cesgranrio (BNDES/Petrobras) e Cebraspe (IPEA/TCU).
- **Foco FGV:** Políticas públicas baseadas em evidências, gestão de riscos, análise de cenários e aplicação de dados/IA na supervisão e estabilidade financeira.

---

## 3. Estratégia para a Prova Discursiva FGV (40 pontos)

- **Formato:** 2 questões de até **30 linhas** e **20 pontos cada** (mínimo de 10 pontos em cada uma), cobrando apenas **Conhecimentos Específicos**.
- **Como a FGV corrige (Comunicados 2024–2025):** Peso típico **60% Macroestrutura** (*Abordagem* + *Progressão*) e **40% Microestrutura** (*Seleção Vocabular* + *Norma Culta*). Atenção máxima à **Seleção Vocabular (−0,5 pt/erro)** — pesa mais que Norma Culta (−0,2/−0,3) e desconta a cada repetição. Zero introdução genérica, responda todos os quesitos em parágrafos diretos (treine com [Simulado_01_Discursiva_Inedita_BCB_FGV.md](file:///Users/emersonmendes/Desktop/BCB/Simulados/Simulado_01_Discursiva_Inedita_BCB_FGV.md)).
- **Temas quentes para treinar (1 a 2 por semana a partir da Semana 5):**
  1. Arquitetura moderna de dados (Lakehouse / Data Mesh + governança e linhagem) para supervisão financeira.
  2. Mitigação de *data leakage*, desbalanceamento e explicabilidade (SHAP) em modelos de risco/fraude.
  3. Desenho de solução com **RAG / LLMs** no setor público abordando *chunking*, *grounding*, *guardrails*, LGPD e risco de alucinação/vazamento.
  4. Avaliação de impacto de política pública/regulatória usando **Inferência Causal** (DiD, PSM ou Controle Sintético).
  5. Governança de dados (DAMA-DMBOK) + privacidade por padrão (LGPD, anonimização, Zero Trust) em pipelines analíticos.
