# Simulado Discursivo Inédito 01 — Auditor BCB 2026 (Perfil 3 – Inteligência de Dados | FGV)

**Condições Reais de Prova (Edital nº 01/2026):**
- **Tempo total:** 4 horas (16h às 20h — 2h por questão)
- **Pontuação:** 2 questões × 20,0 pontos = **40,0 pontos**
- **Nota de corte eliminatória:** mínimo de **10,0 pontos em cada questão**
- **Limite rígido:** até **30 linhas por questão** (o que ultrapassar a linha 30 é desconsiderado)

---

## Questão Discursiva 1 — Arquitetura Lakehouse, Detecção de Fraudes no Pix e Governança LGPD (20 pontos)

**Situação-Problema:**
O Departamento de Supervisão do Banco Central detectou um aumento de esquemas coordenados de contas laranja operando via pagamentos instantâneos (Pix) em múltiplas instituições financeiras, com movimentações fracionadas em janelas de poucos minutos. A Diretoria encomendou à equipe de Inteligência de Dados a concepção de uma plataforma analítica capaz de ingerir eventos transacionais quase em tempo real, detectar redes suspeitas de lavagem de dinheiro com baixo índice de falsos positivos e manter total rastreabilidade regulatória e conformidade legal.

Considerando os conhecimentos de Arquitetura de Dados, Engenharia de Big Data, Ciência de Dados e Governança/LGPD aplicáveis ao Banco Central, redija um texto dissertativo-argumentativo técnico (até **30 linhas**) abordando, obrigatoriamente, os seguintes itens:

1. **Arquitetura de Ingestão e Armazenamento (6,0 pts):** Proponha uma arquitetura baseada em **Data Lakehouse** (camadas Medallion) integrada a mensageria distribuída, justificando o papel de garantias **ACID**, *Time Travel* e formato colunar para auditoria regulatória.
2. **Modelagem Analítica e Métricas de Avaliação (6,0 pts):** Explique como combinar **análise de grafos** com modelos supervisionados em cenário de desbalanceamento extremo, justificando por que **PR-AUC** (e não Acurácia ou ROC-AUC isolada) deve orientar o modelo e como monitorar **Concept Drift** em produção.
3. **Governança, Sigilo Bancário e LGPD (5,0 pts):** Indique os controles obrigatórios de segurança, privacidade e conformidade jurídica à luz da **LC nº 105/2001** (Sigilo Bancário) e da **LGPD (Lei nº 13.709/2018)**, incluindo base legal aplicável ao setor público (art. 23), minimização, controle de acesso e revisão de decisões automatizadas (art. 20).
4. **Coesão, Clareza Técnica e Norma Culta (3,0 pts).**

---

### Espelho Oficial de Correção — Questão 1 (20,0 pontos)

| Critério / Quesito | Pontos | Elementos Obrigatórios no Espelho FGV |
|---|---|---|
| **1. Arquitetura Lakehouse & Streaming** | 6,0 | Ingestão via mensageria distribuída (ex.: Apache Kafka) com particionamento e controle de *offset*; camadas **Medallion** (Bronze: dado bruto imutável; Silver: limpeza, padronização e deduplicação; Gold: tabelas agregadas e *feature store*); formatos abertos com transações **ACID** (Delta Lake / Apache Iceberg) sobre Parquet/ORC; **Time Travel** para reprodutibilidade de auditorias e reconstrução exata do estado dos dados na data do evento. |
| **2. Grafos, Desbalanceamento & MLOps** | 6,0 | Uso de **banco/algoritmos de grafos** (componentes conexas, centralidade, detecção de comunidades/ciclos multi-hop) para extrair *features* relacionais de contas laranja; modelos supervisionados (ex.: Gradient Boosting / GNN) calibrados para eventos raros; justificativa técnica da **PR-AUC** (foca na classe minoritária positiva, evitando o otimismo da ROC-AUC provocado pelo grande volume de verdadeiros negativos); monitoramento contínuo de **Data Drift** (PSI/KS) e **Concept Drift** (mudança no padrão tático dos fraudadores) com *retraining* versionado. |
| **3. Governança, LC 105/2001 & LGPD** | 5,0 | Fundamentação no exercício regular de competência fiscalizadora do BCB (**LC nº 105/2001**, preservando sigilo funcional) e **LGPD art. 7º, III / art. 23** (execução de políticas públicas e competência legal); princípios da necessidade/minimização e pseudonimização; **RBAC/ABAC**, criptografia em trânsito e em repouso, catálogo e linhagem de dados (*data lineage*); explicabilidade (**SHAP**) e governança humana para decisões automatizadas (**art. 20 da LGPD**). |
| **4. Macro/Microestrutura Textual** | 3,0 | Progressão lógica em 5 parágrafos, linguagem impessoal, precisão terminológica, ortografia, concordância, regência e respeito rigoroso às 30 linhas. |

### Padrão de Resposta Nota 20 (28 linhas)

> A contenção de redes coordenadas de contas laranja no ecossistema Pix exige uma arquitetura de inteligência de dados que concilie baixa latência, rastreabilidade jurídica e rigor estatístico sob forte desbalanceamento de classes. Para atender à supervisão do Banco Central, propõe-se uma plataforma orientada a Data Lakehouse, combinada a modelagem relacional em grafos e governança estrita sob a Lei Complementar nº 105/2001 e a LGPD.
>
> Na camada de engenharia, os eventos transacionais devem ser ingeridos por um barramento de mensageria distribuída, como o Apache Kafka, particionado por chave de conta para preservar ordenação e escalabilidade, processados via streaming estruturado em arquitetura Medallion. A camada Bronze armazena registros brutos imutáveis; a Silver executa saneamento, deduplicação idempotente e padronização; e a Gold consolida visões analíticas e uma Feature Store em formato colunar Parquet gerenciado por Delta Lake ou Apache Iceberg. As transações ACID evitam leituras parciais em cargas concorrentes, enquanto o recurso de Time Travel garante reprodutibilidade integral para auditorias regulatórias posteriores.
>
> No plano analítico, a identificação de fracionamento coordenado demanda extrair atributos topológicos via grafos — como centralidade, ciclos curtos e densidade de comunidades entre instituições — que alimentam classificadores supervisionados de alto desempenho. Como fraudes representam fração diminuta das transações, a acurácia é enganosa e a ROC-AUC pode parecer artificialmente elevada pelo excesso de verdadeiros negativos; logo, a seleção de modelos deve priorizar a PR-AUC, complementada por calibração probabilística e ajuste de limiar orientado a custo. Em produção, pipelines de MLOps devem monitorar Data Drift (via PSI e teste KS) e Concept Drift, disparando retreinamento versionado quando fraudadores adaptarem suas táticas.
>
> Sob a ótica jurídica e de governança, o tratamento fundamenta-se na competência fiscalizadora prevista na LC nº 105/2001 e no art. 23 da Lei nº 13.709/2018, observando finalidade, necessidade e minimização. Impõem-se pseudonimização de identificadores pessoais, criptografia em trânsito e em repouso, controle de acesso baseado em papéis (RBAC), catálogo com linhagem ponta a ponta e trilhas de auditoria imutáveis. Por fim, técnicas de explicabilidade como SHAP asseguram auditabilidade dos alertas e viabilizam revisão humana qualificada, mitigando vieses e atendendo ao art. 20 da LGPD.

---

## Questão Discursiva 2 — Inferência Causal, Avaliação de Política Regulatória e IA Generativa (RAG) na Supervisão (20 pontos)

**Situação-Problema:**
O Banco Central implementou uma nova norma prudencial de exigência adicional de liquidez aplicada apenas a instituições financeiras com ativos superiores a um determinado limiar de porte. Um ano após a vigência, a Diretoria deseja: (i) mensurar o **efeito causal real** da norma sobre o custo de crédito ao consumidor, evitando conclusões espúrias por mera correlação; e (ii) disponibilizar aos auditores um assistente baseado em **LLM com RAG** para consultar circulares, resoluções e pareceres internos sem risco de alucinações ou vazamento de documentos sigilosos.

Redija um texto dissertativo-argumentativo técnico (até **30 linhas**) contemplando obrigatoriamente:

1. **Desenho de Inferência Causal (7,0 pts):** Escolha e justifique o método econométrico quase-experimental mais adequado ao cenário descrito (**Regressão Descontínua — RDD** e/ou **Diferenças em Diferenças — DiD**), explicando a **hipótese de identificação** crítica de cada abordagem e um teste de robustez/validade indispensável.
2. **Arquitetura de Assistente LLM com RAG Seguro (6,0 pts):** Detalhe os componentes essenciais de um pipeline **RAG híbrido** (busca lexical + vetorial, *reranking* e citações verificáveis) e as medidas técnicas para mitigar **alucinações** e **Prompt Injection**.
3. **Controle de Acesso e Avaliação Contínua (4,0 pts):** Explique como impor **segurança baseada em permissões no índice vetorial** (*document-level ACL*) para evitar vazamento de sigilo entre departamentos e indique métricas objetivas para avaliar a fidelidade das respostas do RAG.
4. **Coesão, Clareza Técnica e Norma Culta (3,0 pts).**

---

### Espelho Oficial de Correção — Questão 2 (20,0 pontos)

| Critério / Quesito | Pontos | Elementos Obrigatórios no Espelho FGV |
|---|---|---|
| **1. Inferência Causal (RDD / DiD)** | 7,0 | Identificação da **Regressão Descontínua (RDD)** como método natural quando a atribuição depende de um limiar objetivo de porte (ativos), explorando a continuidade das características não observáveis na vizinhança do ponto de corte (teste de manipulação de densidade de **McCrary** + testes de balanceamento de covariáveis); ou combinação com **Diferenças em Diferenças (DiD)** antes e depois da norma, explicitando a hipótese crítica de **tendências paralelas** (*parallel trends*) e teste placebo / *event study* pré-tratamento. |
| **2. Pipeline RAG Híbrido & Segurança** | 6,0 | Segmentação semântica (*chunking*) com metadados normativos (número da resolução, vigência, revogações); recuperação híbrida combinando **BM25 (lexical)** — crucial para códigos de normas e artigos — com **busca vetorial densa** fundida via **RRF** (*Reciprocal Rank Fusion*) e **Reranker** (*Cross-Encoder*); mitigação de alucinação por *grounding* estrito, citações obrigatórias e abstenção quando não houver evidência; defesa contra **Prompt Injection** (separação de instruções de sistema e contexto recuperado, sanitização e *guardrails*). |
| **3. ACL no Índice & Métricas RAG** | 4,0 | Controle de acesso no nível do documento (**ACL / RBAC** filtrado **antes** da recuperação vetorial, nunca apenas no pós-processamento) para impedir vazamento de pareceres sigilosos; métricas de avaliação como **Context Precision/Recall**, **Faithfulness** (fidelidade ao contexto) e **Answer Relevancy** (ex.: framework RAGAS) + auditoria humana periódica. |
| **4. Macro/Microestrutura Textual** | 3,0 | Clareza, estrutura coesa em 5 parágrafos, domínio terminológico, correção gramatical e limite de 30 linhas. |

### Padrão de Resposta Nota 20 (28 linhas)

> A tomada de decisão baseada em evidências no Banco Central demanda métodos rigorosos de identificação causal para mensurar impactos regulatórios, aliados a arquiteturas seguras de inteligência artificial generativa que ampliem a produtividade da supervisão sem comprometer o sigilo institucional.
>
> Como a exigência adicional de liquidez incide exclusivamente sobre instituições acima de um limiar objetivo de ativos, o método quase-experimental mais adequado é a Regressão Descontínua (RDD). Sua hipótese central de identificação é a continuidade das variáveis potenciais e características não observáveis na vizinhança imediata do ponto de corte, o que torna instituições logo acima e logo abaixo do limiar comparáveis localmente. Para validar o desenho, é indispensável aplicar o teste de densidade de McCrary, verificando ausência de manipulação estratégica de balanços para escapar da regra. Complementarmente, pode-se empregar Diferenças em Diferenças (DiD) comparando o período pré e pós-norma, cuja validade exige a hipótese de tendências paralelas, testada empiricamente por estudos de eventos pré-tratamento e testes placebo.
>
> Para o assistente normativo, recomenda-se um pipeline de RAG híbrido estruturado em quatro etapas: ingestão com chunking semântico enriquecido por metadados de vigência e revogação; recuperação combinando busca lexical BM25 — essencial para números exatos de resoluções e artigos — com busca vetorial densa fundida por Reciprocal Rank Fusion (RRF); reordenação por Cross-Encoder (reranker); e geração ancorada com citações verificáveis. Para mitigar alucinações, o modelo deve operar com temperatura baixa e instrução explícita de abstenção quando não houver suporte documental. Contra Prompt Injection, aplicam-se isolamento entre instruções de sistema e trechos recuperados, sanitização de entradas e guardrails de saída.
>
> Por fim, a proteção de pareceres sigilosos exige controle de acesso em nível de documento (ACL/RBAC) aplicado diretamente como filtro prévio na consulta ao índice vetorial, impedindo que trechos não autorizados sequer integrem o contexto enviado ao LLM. A confiabilidade contínua do sistema deve ser auditada em ambiente controlado mediante métricas de Faithfulness (fidelidade factual), Context Recall, Context Precision e Answer Relevancy, assegurando precisão jurídica e conformidade institucional.
