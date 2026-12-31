# Guia Teórico 04 — E3: Engenharia, Integração e Processamento de Dados
**Peso na Prova:** 8 questões (8,9% da Objetiva — **Tier S**) + Alta incidência na Discursiva  
**Tópicos Cobertos:** E3.01 a E3.07 do Edital Verticalizado

---

## 1. ETL, ELT e Captura de Alterações — CDC (E3.01)

| Dimensão | **ETL** (*Extract → Transform → Load*) | **ELT** (*Extract → Load → Transform*) |
| :--- | :--- | :--- |
| **Onde transforma?** | Em servidor/motor intermediário antes de gravar | **Dentro do próprio destino** (DW em nuvem / Lakehouse) |
| **Vantagem principal** | Envia apenas dados limpos/agregados; facilita mascaramento antes da carga | Aproveita elasticidade do destino; ingestão rápida na camada *Bronze*; reprocessamento ágil |
| **Caso típico** | Sistemas legados com DW de armazenamento caro ou dados sensíveis pré-mascarados | Lakehouses modernos (Databricks/Snowflake/BigQuery/Spark) |

- **Validação e Reconciliação:** conferência sistemática entre origem e destino (contagem de linhas, somatórios financeiros `SUM(valor)`, hashes de verificação, integridade de chaves) para impedir falhas silenciosas.
- **CDC (*Change Data Capture*):** captura apenas inserções, atualizações e exclusões incrementais.
  - *Log-based CDC (Debezium sobre WAL/binlog):* **padrão ouro** — lê o log de transações de forma assíncrona com impacto quase zero no banco transacional e captura `DELETE`s físicos!
  - *Query-based (`WHERE updated_at > last_run`):* simples, porém sobrecarrega com leituras periódicas e **não detecta `DELETE`s** físicos sem *soft delete*.
  - *Trigger-based:* grava em tabela de auditoria durante a transação — impacta latência transacional (evitar em sistemas críticos).

---

## 2. Batch, Tempo Real, Streaming e Apache Airflow (E3.02)

- **Batch vs. Micro-batch vs. Streaming:**
  - *Batch:* grandes volumes em janelas programadas (fechamento diário de balancetes); menor complexidade, maior latência.
  - *Streaming contínuo / Micro-batch:* processamento contínuo evento a evento (Apache Flink / Kafka Streams) ou em mini-lotes de segundos (Spark Structured Streaming); essencial para detecção imediata de fraude no Pix.
- **Apache Airflow (Orquestração):**
  - **DAG (*Directed Acyclic Graph*):** grafo direcionado **acíclico** (proibido ciclos/loops!) definindo dependências (`task_a >> task_b`), agendamento (`schedule`) e parâmetros.
  - **Regra de ouro arquitetural:** Airflow é **orquestrador**, NÃO motor de processamento! Nunca carregue GBs de DataFrames dentro dos *workers* ou via **XCom** (XCom é só para metadados pequenos como caminhos S3/datas).
  - **Backfill & Catchup:** reexecução histórica controlada para datas lógicas passadas (`logical_date`).
  - **Idempotência (Cobrança certa!):** reexecutar a mesma tarefa (`retry` ou `backfill`) deve produzir **exatamente o mesmo estado final**, sem duplicar linhas → implemente via particionamento por data com `INSERT OVERWRITE` atômico ou `MERGE`/`UPSERT` determinístico (nunca `INSERT APPEND` cego!).

---

## 3. Integração, Formatos, Mensageria e Apache Kafka (E3.03)

### 3.1 Formatos de Arquivos — Comparação de Prova

| Formato | Orientação | Esquema | Compressão / Desempenho | Uso Ideal |
| :--- | :--- | :--- | :--- | :--- |
| **CSV** | Linha (texto) | Não embutido | Baixa eficiência, sem tipagem nativa | Intercâmbio simples legado |
| **JSON / XML** | Texto hierárquico | Semiestruturado (XML tem XSD) | Verboso (alto custo de I/O e parsing) | APIs REST / SOAP, eventos |
| **Apache Parquet** | **Colunar binário** | **Embutido** | Altíssima compressão + *statistics min/max* por *row group* + **predicate pushdown** | **Padrão ouro analítico (OLAP / Lakehouse)** |
| **Apache Avro** | Linha binário | Embutido + evolução forte | Compacto, ótima serialização rápida | **Streaming / Kafka** e camada *landing* |

### 3.2 APIs REST e Resiliência na Coleta
- Paginação (`cursor` ou `offset`), `timeouts` explícitos, respeito a *rate limits* (`429 Too Many Requests` + header `Retry-After`), retentativas apenas para erros transitórios (429/5xx) com **exponential backoff + jitter**, e validação de esquema (JSON Schema) na entrada.

### 3.3 Mensageria e Apache Kafka
- **Filas (Point-to-Point)** vs. **Tópicos (Publish-Subscribe):** em filas tradicionais (ex.: RabbitMQ clássico), a mensagem é removida após consumo por um consumidor; no **Kafka**, eventos ficam persistidos em log distribuído por um período de retenção configurável, permitindo múltiplos consumidores independentes.
- **Tópicos, Partições, Consumer Groups e Offsets:**
  - Um tópico divide-se em $P$ **partições** (unidade de escalabilidade e paralelismo).
  - **Ordenação estrita existe APENAS dentro de cada partição!** Para manter ordem de transações da mesma conta, use `id_conta` como **chave da mensagem** (*partition key*).
  - Cada partição é lida por **no máximo 1 consumidor dentro do mesmo Consumer Group**. Se houver mais consumidores que partições no grupo, os excedentes ficam ociosos!
  - Diferentes *Consumer Groups* leem o mesmo tópico independentemente usando seus próprios *offsets* (ex.: motor antifraude + BI + arquivamento Lakehouse).
- **Semânticas de Entrega:**
  - *At-most-once:* envia sem garantir reentrega (sem duplicata, pode perder dados).
  - *At-least-once:* garante entrega por *acks* e retentativas (zero perda, pode gerar duplicatas → exige consumidor **idempotente**!).
  - *Exactly-once:* cada evento afeta o estado final exatamente uma única vez (exige coordenação transacional produtor-broker-consumidor).

---

## 4. Processamento Distribuído: Apache Spark e Hadoop (E3.04–E3.05)

### 4.1 Apache Spark
- **Abstrações:**
  - *RDD:* baixo nível, imutável, sem otimizador Catalyst.
  - *DataFrame / Dataset / Spark SQL:* alto nível tabular com esquema; passam pelo **Catalyst Optimizer** (otimização lógica e física, *predicate pushdown*) e **Tungsten** (gerenciamento eficiente de memória off-heap/CPU).
- **Lazy Evaluation:** transformações (`select`, `filter`, `withColumn`, `groupBy`, `join`) apenas montam o DAG lógico; o processamento só dispara quando uma **Ação** (`count`, `collect`, `show`, `write`) é invocada. *(Pegadinha: evite `.collect()` em tabelas grandes — puxa tudo para a RAM do Driver e dá OOM!)*.
- **Transformações Narrow vs. Wide:**
  - *Narrow (`filter`, `map`, `select`):* cada partição pai alimenta no máximo 1 partição filha → **sem movimento de rede**.
  - *Wide (`groupBy`, `distinct`, `join` não-broadcast, `repartition`):* exigem **Shuffle** (redistribuição pela rede + escrita/leitura temporária em disco — maior gargalo do Spark!).
- **Otimizações Críticas de Spark:**
  - **`coalesce(n)` vs. `repartition(n)`:** `coalesce` apenas **reduz** partições juntando-as localmente sem *full shuffle* (cuidado com desbalanceamento); `repartition` aumenta ou reduz executando *full shuffle* para balancear uniformemente.
  - **Broadcast Join:** envia tabela dimensão pequena inteira para todos os *executors*, evitando *shuffle* da tabela fato gigante!
  - **Data Skew (Desbalanceamento de Chaves):** 99% das tarefas terminam rápido e 1 tarefa trava com *OutOfMemoryError* por concentração em chaves nulas ou grandes bancos. **Soluções:** habilitar **AQE (*Adaptive Query Execution*)**, filtrar chaves nulas antes do join, ou aplicar **salting** (prefixo aleatório na chave quente).
  - **Small Files Problem:** milhares de arquivos pequenos degradam listagem e leitura no Lakehouse → resolver com `coalesce`/compactação (`OPTIMIZE` em Delta/Iceberg).

### 4.2 Ecossistema Hadoop (Noções Cobradas)
- **HDFS:** sistema de arquivos distribuído; divide arquivos grandes em blocos (ex.: 128 MB) replicados (fator padrão 3) entre *DataNodes* sob coordenação do *NameNode* (*write-once, read-many*; inadequado para muitos arquivos pequenos ou atualização aleatória).
- **MapReduce:** paradigma clássico em disco (*Map* → *Shuffle/Sort* → *Reduce*) — muito mais lento que Spark para algoritmos iterativos (ML) por gravar intermediários em disco.
- **YARN:** gerenciador/agendador de recursos do cluster (*ResourceManager* + *NodeManagers*).
- **Apache Hive:** camada SQL (**HiveQL**) + **Hive Metastore** sobre arquivos no HDFS/S3, traduzindo consultas para motores como Tez/Spark/MapReduce.

---

## 5. Observabilidade de Pipelines, DataOps e Nuvem (E3.06–E3.07)

### 5.1 Observabilidade e DataOps
- **5 Pilares da Observabilidade de Dados:** **Freshness** (atraso/SLA de chegada), **Volume** (quedas ou picos anômalos), **Schema** (*schema drift* inesperado), **Distribuição** (nulos/valores fora de faixa) e **Linhagem** (impacto a jusante).
- Complementa com **logs estruturados**, **métricas** (latência, *throughput*, taxa de erro), **alertas acionáveis**, **rastreamento distribuído (*tracing*)** e padrão **Circuit Breaker** (interromper publicação na camada Ouro caso testes críticos falhem).
- **DataOps:** aplica práticas ágeis, CI/CD, testes automatizados, versionamento e observabilidade ao ciclo de entrega de dados para reduzir tempo de ciclo e falhas em produção.

### 5.2 Computação em Nuvem e FinOps
- **Modelos de Serviço:** **IaaS** (VMs, rede — usuário gerencia SO), **PaaS** (bancos/clusters gerenciados — provedor gerencia SO/patches), **SaaS** (software pronto — ex.: Power BI Service), **Serverless / FaaS** (execução sob demanda sem gerenciar servidores, escala automática até zero; riscos: *cold start*, *vendor lock-in*, estouro de custos por consultas mal otimizadas).
- **Modelos de Implantação:** Nuvem Pública, Privada, Híbrida e Comunitária.
- **FinOps & Governança em Nuvem:** monitoramento de custos por tags/domínio, separação armazenamento vs. computação, auto-pause/auto-scaling de clusters, ciclo de vida de armazenamento (*hot/cool/archive*), leitura seletiva em Parquet e limites de orçamento (*budgets/alerts*).
- **Portabilidade e Conformidade:** formatos abertos (Parquet, Iceberg, Delta) e contêineres reduzem *lock-in*; exigência de residência de dados no Brasil, criptografia com chaves gerenciadas pelo órgão (BYOK/CMK) e aderência à LGPD/IN GSI.
