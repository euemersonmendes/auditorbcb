# Banco Completo da Prova Discursiva — Nota 20 (Padrão FGV)
**Concurso:** Auditor do Banco Central do Brasil (Edital nº 01/2026 — Perfil 3: Inteligência de Dados)  
**Regras Oficiais (Seção 11 do Edital):**
- **2 questões discursivas** no turno da tarde (**16h00 às 20h00**, 4 horas totais) | Somente **Conhecimentos Específicos**.
- Limite máximo: **30 linhas** por questão | Valor: **20 pontos** cada (total = **40 pontos**, 30,8% da nota das provas).
- **Eliminatório:** Nota **< 10,00 pontos em QUALQUER UMA** das duas questões elimina automaticamente o candidato (item 11.9).
- **Critérios FGV (itens 11.7.1–11.7.2):** (1) acerto das respostas dadas; (2) grau de conhecimento técnico; (3) fluência e coerência. Desconto proporcional por abordagem tangencial, parcial, divagação ou **colagem de textos/questões da prova**. Caneta azul ou preta transparente; **proibido assinar/rubricar/marcar** a folha definitiva (item 11.4).

---

## 1. Rubrica de Autocorreção (Espelho de 20 Pontos)

Use esta tabela após escrever qualquer simulado discursivo à mão em 30 linhas:

| Critério | Pontuação Máxima | Checklist de Verificação |
| :--- | :---: | :--- |
| **Atendimento integral aos quesitos** | **12,0** | Respondi explicitamente a **todos** os subcomandos (A, B, C) sem pular nenhum item ou detalhe pedido? |
| **Profundidade técnica e terminologia do Edital** | **5,0** | Usei os nomes exatos dos conceitos/normas (ex.: *ACID*, *SCD Tipo 2*, *AQE*, *PR-AUC*, *SHAP*, *DiD*, *DAMA-DMBOK*, *art. 13 §4º LGPD*)? |
| **Coesão, clareza e densidade em 30 linhas** | **3,0** | Evitei introdução genérica, evitei repetir palavras do enunciado, mantive 1 parágrafo objetivo por quesito e fechei entre **27 e 30 linhas**? |
| **Descontos / Penalidades** | **-0 a -4,0** | Tangenciamento, letra pouco legível, erro gramatical recorrente ou extrapolação de linha. |

---

## 2. Cinco Redações-Modelo Comentadas (Padrão 20/20 em 28–30 Linhas)

> [!TIP]
> Observe como cada modelo tem **zero enrolação**, abre em 1–2 linhas situando o problema institucional e dedica **1 parágrafo denso e técnico por quesito** (aprox. 90 caracteres por linha manuscrita padrão FGV, fechando entre 28 e 30 linhas).

---

### Modelo 01 — Arquitetura Lakehouse, Data Mesh, Engenharia de Pipelines e FinOps (E1 + E3)
**Tema (do Caderno Inédito 02):** Propor arquitetura Lakehouse + Data Mesh no BCB, detalhar ingestão *batch*/*streaming* (CDC, Kafka, Spark, Airflow, Parquet, idempotência, observabilidade) e controles de qualidade, linhagem e FinOps.

```text
01  A modernização analítica do Banco Central exige superar a fragmentação entre Data Lakes e
02  Data Warehouses legados, conciliando escala, rastreabilidade regulatória e eficiência operacional.
03  Nesse contexto, a adoção da arquitetura Data Lakehouse sobre formatos abertos de tabela — como
04  Delta Lake ou Apache Iceberg — elimina a duplicação de dados entre BI e Ciência de Dados ao
05  prover transações ACID, controle de versão (time travel) e validação de esquema (schema
06  enforcement) diretamente sobre o armazenamento em nuvem. Associada aos princípios do Data Mesh,
07  essa arquitetura descentraliza a propriedade dos dados aos domínios especializados (como Pix,
08  Câmbio e Supervisão), tratando-os como produtos de dados com contratos e SLAs claros, sobre uma
09  plataforma self-serve apoiada por governança computacional federada de segurança e metadados.
10  Para integrar cargas em lote e tempo real com resiliência, fontes transacionais críticas devem
11  utilizar Change Data Capture (CDC) baseado em leitura assíncrona de logs (WAL/binlog),
12  publicando eventos em tópicos do Apache Kafka particionados por chave de negócio para preservar
13  ordenação e escalar via consumer groups independentes. No processamento batch e na consolidação
14  em camadas (Bronze, Prata e Ouro), o Apache Airflow atua exclusivamente como orquestrador de
15  DAGs acíclicas, acionando jobs distribuídos em Apache Spark (com AQE e mitigação de data skew)
16  sobre arquivos Apache Parquet, cujo armazenamento colunar e estatísticas por bloco viabilizam
17  predicate pushdown. A resiliência exige pipelines idempotentes — mediante sobrescrita atômica de
18  partições ou operações MERGE em retries e backfills — além de observabilidade contínua dos
19  cinco pilares (freshness, volume, esquema, distribuição e linhagem) com alertas e circuit breakers.
20  Por fim, a auditabilidade regulatória demanda validações automatizadas de qualidade (completude,
21  unicidade, consistência e reconciliação de somatórios contábeis frente à origem) integradas ao
22  catálogo de metadados e à linhagem ponta a ponta das transformações. Em paralelo, a sustentabilidade
23  orçamentária em nuvem requer práticas de FinOps: particionamento físico alinhado aos filtros das
24  consultas, compactação periódica para evitar small files, políticas de retenção por camadas de
25  armazenamento (hot/archive), elasticidade com auto-scaling/auto-pause de clusters analíticos e
26  rastreamento de custos por domínio produtor, assegurando governança, desempenho e valor público.
```
*(26 linhas de texto contínuo de alta densidade; em letra manuscrita regular ocupa 28–30 linhas na folha definitiva.)*

---

### Modelo 02 — LLMs, RAG, Segurança em IA Generativa e LGPD (E6 + E7)
**Tema (do Caderno Inédito 01):** Implantar assistente interno no BCB com LLMs + RAG sobre normativos e relatórios sigilosos, cobrindo recuperação, riscos/guardrails, LGPD e supervisão humana.

```text
01  A utilização de Modelos de Linguagem de Grande Porte (LLMs) na consulta a normativos prudenciais
02  e relatórios de supervisão do Banco Central requer arquitetura fundamentada e controles rigorosos.
03  Para superar limitações de contexto e desatualização, recomenda-se a Geração Aumentada por
04  Recuperação (RAG). Na ingestão, os documentos devem passar por chunking estruturado por artigos
05  e seções com sobreposição controlada para preservar coerência semântica. Na consulta, a busca
06  híbrida — combinando recuperação lexical (BM25) para códigos normativos exatos e busca vetorial
07  densa por embeddings para similaridade semântica — maximiza a revocação, enquanto um estágio
08  posterior de reranking (cross-encoder) reordena os trechos candidatos, entregando ao LLM apenas
09  o top-k mais pertinente para fundamentação (grounding) com citação explícita da fonte.
10  Quanto aos riscos específicos de IA Generativa, três controles são indispensáveis. Primeiro, contra
11  alucinações e erros factuais, aplicam-se temperatura baixa, prompts restritivos ao contexto
12  recuperado e monitoramento contínuo da métrica de fidelidade (faithfulness). Segundo, contra
13  injeção indireta de prompt oculta em documentos externos, deve-se segregar estritamente instruções
14  de sistema e dados recuperados, impor privilégio mínimo às ferramentas (tool calling) e aplicar
15  guardrails de validação de entrada e saída. Terceiro, para evitar vazamento de dados sigilosos,
16  a solução deve operar em ambiente privado/isolado com política de retenção zero, redação prévia
17  de identificadores desnecessários e criptografia em trânsito e em repouso.
18  Sob a ótica da LGPD e da governança, aplicam-se Privacy by Design e minimização, mantendo
19  controles de acesso baseados em papéis e atributos (RBAC/ABAC) espelhados diretamente nos
20  filtros do banco vetorial para impedir recuperação indevida de peças sigilosas, além de trilhas
21  completas de auditoria de prompts, trechos recuperados e respostas. Finalmente, a supervisão
22  humana (human-in-the-loop) é inegociável: a IA atua como apoio à triagem e síntese, cabendo ao
23  auditor validar independentemente citações normativas e números antes de qualquer ato decisório.
```

---

### Modelo 03 — Modelo Desbalanceado (XGBoost), Data Leakage, SHAP e MLOps (E6 + E2)
**Tema (do Caderno 10):** Modelo XGBoost para detecção de operações suspeitas (0,4% positivos), acurácia enganosa de 99,5%, prevenção de vazamento, explicabilidade SHAP e ciclo MLOps com MLflow.

```text
01  Em problemas de supervisão financeira com desbalanceamento severo — como 0,4% de operações
02  suspeitas —, a acurácia global de 99,5% é enganosa, pois um classificador trivial que prediz
03  apenas a classe majoritária alcança 99,6% sem detectar qualquer ilícito. Deve-se priorizar
04  métricas sensíveis à classe minoritária, especialmente a área sob a curva Precisão-Revocação
05  (PR-AUC), além de Precisão, Revocação (Recall) e F1-Score, calibrando o limiar de decisão
06  conforme os custos assimétricos entre falsos negativos (ilícitos não detectados) e falsos
07  positivos (esforço de apuração). Para evitar vazamento de dados (data leakage), a validação exige
08  divisão estritamente temporal (out-of-time), encapsulamento de imputação, escalonamento e
09  eventual SMOTE em Pipelines ajustados apenas nos dados de treino, além da remoção rigorosa de
10  variáveis pós-evento geradas somente após a instauração da apuração.
11  Para conferir transparência aos auditores em modelos baseados em árvores (XGBoost), adota-se o
12  método SHAP (SHapley Additive exPlanations), fundamentado na teoria dos jogos cooperativos. O
13  SHAP quantifica de forma aditiva e consistente tanto a importância global dos atributos quanto
14  a explicação local de cada alerta individual, indicando quais variáveis elevaram ou reduziram o
15  escore frente ao valor base — ressaltando-se que explica associações do modelo, não causalidade.
16  Complementarmente, deve-se auditar o desempenho por subgrupos e inspecionar variáveis proxy para
17  mitigar vieses discriminatórios injustificados antes da validação independente do modelo.
18  Em produção, a sustentabilidade operacional requer MLOps estruturado com MLflow: rastreamento
19  reprodutível de experimentos (hiperparâmetros, código, sementes, métricas e artefatos),
20  versionamento formal no Model Registry (Staging/Production) e empacotamento em contêineres Docker
21  orquestrados em Kubernetes com pipelines CI/CD. Após o deploy, monitoram-se continuamente o
22  data drift nas distribuições de entrada (via PSI/teste KS) e o concept drift na queda das
23  métricas com rótulos confirmados, acionando retreinamento controlado e fallback seguro.
```

---

### Modelo 04 — Inferência Causal, Análise de Sobrevivência e Valores Extremos (E4)
**Tema (do Caderno Inédito 03):** Avaliar impacto causal de regra no Open Finance sobre custo de crédito para PMEs (adesão obrigatória acima de corte de ativos), modelar tempo até *default* com censura e medir risco de cauda.

```text
01  Avaliar o impacto regulatório de normas do Banco Central exige rigor metodológico para isolar
02  efeitos causais de fatores confundidores e modelar adequadamente riscos temporais e extremos.
03  Uma comparação simples de médias entre bancos aderentes e não aderentes produz estimativa
04  viesada pelo viés de seleção, pois instituições maiores diferem estruturalmente em custo de
05  captação e perfil de carteira. Como a obrigatoriedade incide acima de um limiar objetivo de
06  ativos, a Regressão Descontínua (RDD) nítida explora a descontinuidade exatamente ao redor do
07  corte, exigindo verificar ausência de manipulação estratégica via teste de densidade de McCrary
08  e sensibilidade à largura da janela (bandwidth), ciente de que o efeito estimado é local. De
09  forma complementar, caso haja histórico pré-norma para grupos comparáveis, aplica-se
10  Diferenças-em-Diferenças (DiD), sustentado pela hipótese de tendências paralelas verificada por
11  testes de pré-tendência (event study) e placebos temporais com erros-padrão clusterizados.
12  Para modelar a inadimplência ao longo do ciclo dos contratos, a regressão logística simples é
13  inadequada porque ignora o tempo até o evento e descarta ou distorce contratos ainda adimplentes
14  ao fim da janela ou quitados antecipadamente (censura à direita). A Análise de Sobrevivência
15  resolve essa limitação: o estimador não paramétrico de Kaplan-Meier mantém os registros censurados
16  no conjunto em risco até sua saída para estimar S(t), enquanto o modelo semiparamétrico de Cox
17  quantifica razões de risco (hazard ratios) por covariáveis sem assumir forma para o risco basal,
18  condicionado à validação do pressuposto de riscos proporcionais pelos resíduos de Schoenfeld.
19  Por fim, como perdas extremas exibem caudas pesadas subestimadas pela distribuição Normal,
20  emprega-se a Teoria de Valores Extremos via método POT (Peaks Over Threshold), ajustando a
21  Distribuição Generalizada de Pareto (GPD) aos excessos acima de um limiar u escolhido pelo
22  compromisso viés-variância. Na comunicação executiva, os achados devem incluir intervalos de
23  confiança, distinção clara entre correlação e causalidade e limites explícitos de validade externa.
```

---

### Modelo 05 — Governança DAMA-DMBOK, Qualidade, LGPD e Zero Trust (E7 + E8)
**Tema (do Caderno 11):** Programa analítico integrando dados sigilosos e cadastrais de pessoas físicas no BCB: governança DAMA, privacidade/ambientes de teste e segurança Zero Trust/IA responsável.

```text
01  A integração de bases sigilosas com dados cadastrais de pessoas físicas em programas analíticos
02  do Banco Central requer alinhamento estrito entre governança, privacidade e segurança cibernética.
03  Sob o referencial do DAMA-DMBOK, a governança deve segregar claramente três papéis: o Data Owner
04  (gestor de negócio com autoridade decisória sobre classificação e acesso ao domínio), o Data
05  Steward (curador operacional responsável por glossário, metadados e qualidade diária) e o Data
06  Custodian (TI encarregada da guarda técnica, infraestrutura, backups e controles). A qualidade
07  deve ser monitorada continuamente nas dimensões críticas — completude, exatidão, consistência,
08  unicidade, validade, integridade, atualidade e tempestividade — com perfilamento automatizado,
09  análise de causa-raiz na origem e catálogo corporativo com linhagem ponta a ponta auditável.
10  Em conformidade com a LGPD (Lei nº 13.709/2018), a arquitetura deve incorporar Privacy by Design
11  e minimização, limitando o uso de dados pessoais ao estritamente necessário para o cumprimento
12  de obrigação legal/regulatória e políticas públicas (arts. 7º e 23), com registro formal de
13  operações e indicação do Encarregado (DPO). Para ambientes de desenvolvimento e homologação/teste,
14  é imperativo distinguir anonimização de pseudonimização: enquanto a anonimização irreversível
15  retira o dado do escopo da lei, a pseudonimização (com chave separada reversível, art. 13, § 4º)
16  mantém o dado sujeito à LGPD; logo, ambientes de teste devem usar mascaramento robusto ou dados
17  sintéticos que preservem propriedades estatísticas sem expor titulares reais.
18  Por fim, a segurança da plataforma apoia-se no modelo Zero Trust ("nunca confie, sempre verifique")
19  e nos controles das normas ISO/IEC 27001 e 27002: controle de acesso granular combinando RBAC e
20  ABAC sob privilégio mínimo e segregação de funções, criptografia em trânsito (TLS) e em repouso
21  com gestão segura de chaves/segredos, trilhas imutáveis de auditoria e plano de resposta a
22  incidentes (art. 48 da LGPD). Em modelos preditivos, realiza-se Avaliação de Impacto Algorítmico
23  com testes de equidade para mitigar discriminação por proxies, mantendo supervisão humana efetiva.
```

---

## 3. Dez Temas Extras de Treino (Esqueletos Rápidos — E1 a E8)

Use estes temas extras nos treinos das Semanas 5 a 14:

| # | Eixos | Cenário / Enunciado Resumido | Quesitos Obrigatórios para Responder em 30 Linhas |
| :---: | :---: | :--- | :--- |
| **06** | **E1** | Migração de sistema legado OLTP para DW dimensional com histórico de alterações societárias e lentidão em queries SQL | (1) Modelagem Estrela + grão + SCD Tipo 2 (`surrogate key`, vigência); (2) Otimização SQL: SARGability, `EXPLAIN`, índices B-Tree vs. Bitmap, particionamento; (3) Isolamento ACID e `WINDOW FUNCTIONS` em relatórios. |
| **07** | **E2** | Conversão de notebooks exploratórios Python/R para microsserviço produtivo auditável | (1) Modularização, Git/PR/Code Review e testes (unitário, integração, qualidade de dados); (2) Lockfile, *random seeds*, Docker vs. VM e orquestração Kubernetes; (3) Pipeline CI/CD automatizado. |
| **08** | **E3** | Pipeline Spark + Airflow com falha de *OOM* por *data skew* e duplicação em *retries* | (1) Diagnóstico de *shuffle/data skew* + AQE, *broadcast join* e *salting*; (2) Idempotência em DAGs Airflow e *backfill* seguro; (3) Observabilidade (5 pilares) e reconciliação financeira. |
| **09** | **E4** | Estudo em painel de 120 bancos avaliando linha de liquidez (multicolinearidade, heterocedasticidade, endogeneidade) | (1) Viés de *Pooled OLS* + Painel Efeitos Fixos vs. Aleatórios (Teste de Hausman); (2) Diagnóstico/tratamento de VIF, White/Breusch-Pagan e autocorrelação com erros clusterizados; (3) Significância estatística vs. econômica. |
| **10** | **E5** | Reformulação de painel executivo Power BI lento, com eixos truncados e cores inacessíveis | (1) Modelo Estrela `1:*` unidirecional + `dCalendario` + Medidas DAX (`CALCULATE`, `DIVIDE`) vs. colunas calculadas; (2) Correção de eixo Y em barras, palettes *colorblind-safe* e redução de *chartjunk*; (3) KPIs (eficiência/eficácia/efetividade) e *storytelling* de incertezas. |
| **11** | **E6** | Agentes de IA autônomos consultando bases internas SQL e redigindo minutas técnicas | (1) Arquitetura de agente (planejamento, *tool calling*, memória curto/longo prazo); (2) Riscos: *indirect prompt injection*, execução SQL destrutiva e loops infinitos → SQL *read-only*, *sandbox*, `max_steps` e *guardrails*; (3) Logs de execução e *human-in-the-loop*. |
| **12** | **E7** | Vazamento de dados em incidente com operador em nuvem e uso de IA sem validação independente | (1) Papéis LGPD (Controlador vs. Operador), comunicação à ANPD e ao titular (art. 48) e prevenção (*Privacy by Design*); (2) Gestão de risco de modelo (inventário, validação independente, *fallback*); (3) Controles ISO 27001/27002 e backup 3-2-1 / RPO-RTO. |
| **13** | **E8** | Priorização de 15 projetos de SupTech com orçamento restrito e gestão híbrida | (1) Decomposição analítica + Análise Multicritério (MCDA/AHP) com análise de sensibilidade; (2) Alocação ótima (Programação Linear/Inteira) e gestão híbrida (marcos regulatórios + *sprints*); (3) Gestão de riscos (inerente vs. residual), ADKAR/cultura de dados e *accountability*. |
| **14** | **E3+E6** | Sistema antifraude no Pix em tempo real (baixa latência, *streaming* e *drift*) | (1) Ingestão Kafka (*partition key*, *consumer groups*, *at-least-once* + idempotência); (2) Inferência em baixa latência com MLflow/Docker/K8s e ajuste de *threshold* por custo; (3) Monitoramento de *data/concept drift* e *shadow deployment*. |
| **15** | **E1+E4** | Detecção de redes de lavagem de dinheiro combinando grafos e econometria espacial/estatística | (1) Banco NoSQL orientado a grafos (travessias de múltiplos *hops*) integrado ao Lakehouse; (2) Métricas de centralidade + modelos de anomalia semissupervisionados/DBSCAN e prevenção de *leakage*; (3) Explicabilidade e cadeia de custódia/auditabilidade da evidência. |

---

## 4. Folha de Treino Estruturado (Copie ou use no Painel Interativo)

```text
================================================================================
TREINO DISCURSIVO BCB 2026 — FOLHA MODELO (30 LINHAS)
Tema: ____________________________ | Tempo: ____ min (Meta: <= 60 min)
================================================================================
[Planejamento Rápido — Máx. 10 min]
- Micro-abertura (L1–L2):
- Quesito A (L3–L11) — palavras-chave obrigatórias:
- Quesito B (L12–L20) — palavras-chave obrigatórias:
- Quesito C (L21–L29) — palavras-chave obrigatórias:
- Fecho (L30):
--------------------------------------------------------------------------------
01:
02:
...
30:
--------------------------------------------------------------------------------
[Autoavaliação após Espelho]
Atendimento aos quesitos (0–12): ___ | Profundidade (0–5): ___ | Coesão (0–3): ___
TOTAL: ___ / 20,0   (Mínimo eliminatório no Edital: 10,00 em CADA questão!)
Pontos faltantes registrados no Caderno de Erros? [ ] Sim
================================================================================
```
