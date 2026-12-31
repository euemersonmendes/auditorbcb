# Dossiê de Inteligência: Análise Minuciosa das Últimas Provas da FGV (2024–2026)

**Foco:** Auditor do Banco Central do Brasil — Edital nº 01/2026 (Perfil 3 – Inteligência de Dados | Prova: 11/04/2027)
**Base empírica:** Cadernos oficiais, gabaritos definitivos, resultados de discursivas e levantamentos estatísticos das provas FGV de **2024, 2025 e 2026**.

---

## 1. Mapa das Provas Recentes da FGV Analisadas (2024–2026)

| Prova / Ano | Cargo / Perfil | Aplicação | Estrutura & Anulações (Gabarito Definitivo) | Fonte |
|---|---|---|---|---|
| **CVM 2024** | Analista – Perfil 7: Ciência de Dados | 23/06/2024 | 110q (40 CG + 70 CE) + Discursiva 40 pts. **2 anuladas** na tarde (`Q57`, `Q62`). | [FGV CVM 2024](https://conhecimento.fgv.br/concursos/cvm24) |
| **STN 2024** | Auditor Federal de Finanças e Controle (TI) | 07/07/2024 | 110q (40 CG + 70 CE peso 2) + Redação 40–60 linhas (60 pts, mín. 24). | [Folha Qconcursos](https://folha.qconcursos.com/n/concurso-stn-2024-gabaritos) |
| **TCE-PA 2024** | Auditor de Controle Externo – Ciência de Dados | 11/08/2024 | 100q + Discursiva (25 linhas). | [QConcursos TCE-PA](https://www.qconcursos.com/questoes-de-concursos/provas/fgv-2024-tce-pa-auditor-de-controle-externo-area-administrativa-ciencia-de-dados/questoes) |
| **TJ-RR 2024** | Analista Judiciário – Ciência de Dados e Analytics | 16–17/11/2024 | 70q + Dissertativa. | [QConcursos TJ-RR](https://www.qconcursos.com/questoes-de-concursos/provas/fgv-2024-tj-rr-analista-judiciario-ciencia-de-dados-e-analytics) |
| **TCE-PI 2025** | Auditor – TI (Sistemas, Eng. Dados e Ciência de Dados) | 11/01/2025 | 100q + Parecer Técnico (90L, 100 pts) + 2 Discursivas (20L, 50 pts cada). | [FGV TCE-PI](https://conhecimento.fgv.br/concursos/tcepi) |
| **CNU 2025** | Bloco Temático 3: Ciência, Dados e Tecnologia | 05/10 e 07/12/2025 | 90q (30 CG + 60 CE) + 2 Discursivas (30L, 45 pts). | [Estratégia CNU](https://concursos.estrategia.com/portal/cnu-2025-prova-discursiva/) |
| **ALEGO 2026** | Analista Legislativo – Ciência de Dados | 08/02/2026 | 70q + 2 Discursivas (30L, 20 pts, mín. 10). **0 anuladas**. | [Caderno ALEGO PDF](https://conhecimento.fgv.br/sites/default/files/concursos/analista-legislativo-analista-de-ciencia-de-dados-cns101-tipo-1.pdf) |
| **TCE-PE 2026** | Auditor – Tecnologia da Informação (Reaplicação) | 23 e 30/08/2026 | 80q + 1 Estudo de Caso (20 pts, mín. 12). **0 anuladas**. | [FGV TCE-PE](https://conhecimento.fgv.br/concursos/tcepe) |
| **DATAPREV 2026** | Analista de TI – Inteligência da Informação | 11/10/2026 | 70q (4h; 24q PT+EN). **1 anulada** (`Q66` autovalores). | [FGV DATAPREV 2026](https://conhecimento.fgv.br/concursos/dataprev26) |

---

## 2. Padrões Reais em Conhecimentos Específicos (Dados, IA, SQL, Big Data & LGPD)

### O que a FGV realmente cobrou nas provas 2024–2026 (8 Questões Reais Dissecadas)

1. **Defaults obscuros de bibliotecas Python (`CVM 2024 Q26`, Gab. A):** Em `tf.keras.layers.Dense(...)`, quando `activation` não é informada (`None`), o padrão é **`linear`** — e não `ReLU` ou `sigmoid`. A FGV fixa versões exatas (`Python 3.10.12`, `NLTK 3.8.1`, `scikit-learn 1.7.2`, `Keras 3.0`) e cobra detalhes de API.
2. **Leitura de código PyTorch / scikit-learn / Pandas / R (`CVM 2024 Q23/Q42`, `ALEGO 2026 Q50`, `DATAPREV 2026 Q62`):**
   - `CVM 2024 Q23`: Leitura de classe `nn.Module` (`CVMNet`) com `nn.Linear`, `nn.Tanh()`, `nn.Dropout(0.2)` e `nn.Softmax(dim=-1)`.
   - `ALEGO 2026 Q50` (Gab. B): Saída exata de `LinearDiscriminantAnalysis().predict([[-0.8, -2]])` → **`[1]`** (atenção à formatação de array!).
   - `CVM 2024` (NLTK): `word_tokenize` + `stopwords.words('portuguese')` é *case-sensitive* (mantém `"Eu"` maiúsculo e pontuação `'!'`).
   - `DATAPREV 2026 Q62`: Equivalência direta entre `dplyr::group_by() + summarise()` (R) e `pandas.groupby()` (Python).
3. **Detecção de anomalias (`CVM 2024 Q5`, Gab. A):** Para outliers isolados em tráfego de rede de alta dimensão, a resposta certa foi **`Isolation Forest`** (superando distratores reais como `LOF`, `IQR` e `DBSCAN`).
4. **A pegadinha mais polêmica da FGV em MLOps (`CVM 2024 Q17`, Gab. E — NÃO ANULADA):** Modelo treinado em valores `[1, 10]` cai de 94% para 72% de acurácia com média/DP deslocando de `(4,89; 3,08)` para `(5,34; 3,68)`. A maioria marcou **(B) `drifting`**, mas a FGV manteve **(E) ruído por valores fora do intervalo**! **Lição:** taxa de anulação da FGV é baixíssima (**0 a 2 questões por prova de 70–80 itens**) — não conte com recursos e leia a literalidade numérica do enunciado.
5. **Tokenização em LLMs (`CVM 2024 Q22`, Gab. C):** **`BPE` e `WordPiece`** como algoritmos de subpalavras que reduzem vocabulário sem perder capacidade de reconstruir tokens válidos (distratores misturavam `UMAP`, `T5` e `GTE`). Já em `DATAPREV 2026` (`Q4375782`), LLMs foram cobrados pelo fundamento probabilístico (previsão estatística do próximo token) e pelo risco de remover *stop words* como `"não"` em Transformers.
6. **Cointegração em Econometria (`CVM 2024 Q60`, Gab. E):** Duas séries macroeconômicas $I(1)$ submetidas ao teste de **Engle-Granger** em que o teste ADF nos resíduos **não rejeita $H_0$** (raiz unitária). Conclusão correta: resíduos são não estacionários → séries **NÃO são cointegradas** (regressão espúria).
7. **Troca cirúrgica de termos em Spark (`DATAPREV 2026 Q64`, Gab. B — `V-F-V`):** A FGV inverteu *transformações* (**lazy**) com *ações* (**eager**) no Apache Spark, ao lado de MapReduce (disco) vs. Spark (memória) e replicação HDFS vs. *RDD lineage*.
8. **Pseudonimização vs. Privacidade Diferencial (`CVM 2024 Q24`, Gab. C):** Remover nomes e atribuir IDs sequenciais é **pseudonimização** (continua reidentificável); contra ataques de vinculação com **bases externas**, a técnica pedida foi **privacidade diferencial** (e não *k-anonymity*). Em `TJ-RR 2024`, cobrou-se a dimensão **Validade** (DAMA-DMBOK).

### Alerta Estratégico de Fronteira (Perfil 3 do BCB)
- **Mix Clássico + Fronteira:** A FGV ainda cobra OLAP clássico (`Slice`, `Dice`, `Pivot`, `Roll-up`, `Drill-down` — CVM 2024 Q39), características de DW (ALEGO 2026 Q62), Power BI REST APIs/Embedding (ALEGO 2026 Q66) e até PMBOK/EVA.
- **Baixo acervo FGV em temas de fronteira do BCB 2026:** Inferência Causal (DiD/RDD/Controle Sintético/PSM), Análise de Sobrevivência (Kaplan-Meier/Cox), Teoria de Valores Extremos (GEV/GPD), DAX avançado e RAG/Agentes ainda quase não aparecem nas provas FGV 2024–2026 — por isso o treino com **questões inéditas de alto nível** (nossos 3 `Cadernos_Ineditos_FGV/`) é o seu maior diferencial competitivo.

---

## 3. Raio-X das Provas Discursivas da FGV (2024–2026)

### Taxas Reais de Eliminação (PDFs Oficiais FGV)
| Concurso / Perfil | Corrigidas | Aprovados | Eliminados | Faixa de Notas | Destaque Crítico |
|---|---|---|---|---|---|
| **CVM 2024 – Perfil 7 (Ciência de Dados)** | 75 | 74 | **1,3%** | 17,5 – 40,0 / 40 | 1 candidato gabaritou (40/40); topo acima de 37,5 definiu vagas imediatas. |
| **CVM 2024 – Perfil 8 (TI / Sistemas)** | 48 | 11 | **77,1%** | 16,4 – 24,1 / 40 | Massacre técnico: nota máxima mal passou de 60%. |
| **CVM 2024 – Perfil 9 (TI / Infra/Seg.)** | 48 | 27 | **43,8%** | 16,0 – 27,0 / 40 | Quase metade dos habilitados caiu na discursiva. |
| **TCE-PI 2025 – TI (Sistemas/Eng./Ciência de Dados)** | — | 36 | — | 50 – 101 / 200 | **31 dos 36 aprovados tiraram ZERO (0/50) na Questão 1!** |

### Mecânica Oficial de Correção e Descontos (Comunicados FGV 2024–2025)
- **Divisão típica:** **60% Macroestrutura** (*Abordagem do Tema* + *Progressão Textual*) e **40% Microestrutura** (*Seleção Vocabular* + *Norma Culta*) — ou **50% Específicos / 50% Português** (CNU 2025, onde zerar Específicos elimina sem corrigir Português).
- **Desconto oculto que mais derruba candidatos de TI:** Nos comunicados oficiais da FGV de 2024, **Seleção Vocabular** (trocar termo técnico preciso por palavra genérica, parônimo ou marca de oralidade) desconta **−0,5 ponto por erro**, mais pesado que **Norma Culta (−0,2 a −0,3 ponto por erro)**! E **erros repetidos descontam toda vez que aparecem**.
- **Espelho hiperespecífico:** A banca pontua termos técnicos exatos, normas/artigos e respostas diretas a cada verbo de comando. Introdução filosófica longa (*abordagem diluída*) e pular um subitem (*abordagem parcial*) são as causas nº 1 de notas travadas entre 9 e 12/20.

---

## 4. Estatísticas Recentes de Conhecimentos Gerais FGV (2025–2026)

### Língua Portuguesa FGV em 2026 (TEC Concursos, 01/08/2026 — ~395 questões)
1. **Semântica:** **15,44%** (61q) — *saltou do patamar histórico de ~7,5% (2020–2025) para 1º lugar isolado em 2026!*
2. **Morfologia:** **14,68%** (58q) — *foco forte em adjetivos, preposições, advérbios, palavra "se" e tempos/modos verbais.*
3. **Interpretação de Textos:** **13,92%** (55q) — *somada a Semântica e Coesão, mantém ~37% de peso textual direto.*
4. **Coerência e Coesão Textual:** **7,85%** (31q)
5. **Sintaxe:** **7,59%** (30q)
6. **Reescrita / Substituição:** **7,59%** (30q)
7. **Tipologia e Gênero Textual:** **7,34%** (29q)
8. **Ortografia:** **6,58%** (26q) — *voltou ao Top 10 geral FGV em 2026.*
9. **Linguagem:** **6,58%** (26q)
10. **Regência:** **2,78%** (11q)

### Inglês (8q), RLM (6q) e Legislação (6q)
- **Inglês (26,7% dos Gerais no BCB):** Textos longos e densos cobrando inferência (sem extrapolação), vocabulário contextual, falsos cognatos, conectores e referência pronominal.
- **RLM (6q):** Equivalência/negação da condicional (`Se P → Q`) e quantificadores caíram em **10 de 16 provas** FGV recentes; porém em provas fiscais/controle (TCE-SC 2026, RFB), a banca carrega em **proporcionalidade, variação percentual de ida/volta e combinatória com restrições** — grandes drenos de tempo se feitos por força bruta.
- **Legislação & Ética (6q):** Quase metade das questões jurídicas da FGV vem em **caso concreto** com alternativas de *"conclusão certa e fundamento errado"*.
  - **Lei 8.429/92 (pós-14.230/21):** **Art. 17** é o mais cobrado, ao lado dos arts. 1º, 9º–12, 16 e 23 (dolo específico obrigatório).
  - **Lei 12.846/13:** Casos com "Sociedade Empresária Alfa/Beta" cobrando arts. 5º e 6º (responsabilidade objetiva da PJ + subjetiva de dirigentes) e leniência sem isenção do dano integral.
  - **Lei 8.112/90:** Formas de provimento (art. 8º), responsabilidades, PAD e independência das esferas.
  - **LGPD (no BCB está em E7):** Crescimento forte de questões **cruzadas entre LAI (art. 31) e LGPD (arts. 23–30, poder público)**.

---

## 5. Plano de Ação Prático — 5 Ajustes Imediatos na Sua Preparação até 11/04/2027

1. **Resolva na íntegra as 3 provas-espelho da FGV:** Baixe e faça cronometradas **CVM 2024 (Perfil 7)**, **ALEGO 2026 (Ciência de Dados)** e **DATAPREV 2026 (Inteligência da Informação)** — elas são o DNA real mais próximo do seu Perfil 3.
2. **Crie um mini-caderno de "Defaults e Sintaxe Real de Bibliotecas Python/R":** Liste parâmetros padrão de `Keras/PyTorch`, `scikit-learn`, `pandas`, `NumPy`, `NLTK/spaCy` e mapeamento `dplyr ↔ pandas`.
3. **Treine Português FGV focado no novo Top 3 de 2026 (44% da prova):** Semântica (15,4%), Morfologia (14,7%) e Interpretação (13,9%) + Reescrita/Coesão (15,4%), sem negligenciar Ortografia.
4. **Blindagem de Discursiva com foco em Seleção Vocabular (−0,5/erro):** Escreva à mão dentro das 30 linhas, zero introdução genérica, 1 parágrafo por quesito na ordem exata do comando, usando nomenclatura técnica e artigos literais.
5. **Não negligencie o "clássico" enquanto domina a fronteira:** Mantenha revisão viva de OLAP (`Slice/Dice/Roll-up/Drill-down`), DW, cointegração (ADF/Engle-Granger) e APIs de Power BI ao lado de Lakehouse, Causalidade e RAG/Agentes.
