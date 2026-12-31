# Caderno 07 — `07_BCB_E3_Engenharia_BigData`
## Módulo II (E3): Engenharia, Integração e Processamento de Dados (8 questões na prova | Meta: 20q/semana)
**Filtro de referência:** Banca FGV | 2021–2026 | Nível Superior (TCU, CGU, CVM, STN, SEFAZ, Câmara, Senado) + Cebraspe/Cesgranrio (Airflow, Kafka, Spark)  
**Formato:** 10 Questões Objetivas inéditas estilo FGV + 1 Questão Discursiva (até 30 linhas / 20 pontos)  
**Instrução:** Resolva todas antes de consultar o gabarito comentado ao final.

---

## Parte I — Questões Objetivas

### Questão 01 (ETL vs. ELT em Nuvem)
Uma diretoria decide migrar seus processos de integração para um moderno Data Warehouse/Lakehouse em nuvem com grande capacidade elástica de processamento SQL distribuído, passando a ingerir dados brutos diretamente na camada *landing/bronze* e realizar as transformações analíticas dentro do próprio destino.

Essa mudança caracteriza a transição de **ETL** para **ELT**, cuja principal vantagem nesse cenário é:

A) aproveitar o poder computacional escalável do ambiente analítico de destino, reduzir o tempo até a disponibilização dos dados brutos (*raw*) e facilitar reprocessamentos caso novas regras de negócio surjam.  
B) restringir a ingestão exclusivamente a arquivos CSV menores que 100 MB.  
C) impedir que dados sensíveis sejam mascarados antes de chegar ao destino, o que torna o ELT obrigatório para dados sigilosos sem tratamento prévio.  
D) exigir que todas as transformações sejam feitas em servidores locais *on-premises* antes do upload.  
E) eliminar qualquer necessidade de validação ou qualidade de dados.
---

### Questão 02 (Orquestração e Apache Airflow)
No **Apache Airflow**, um engenheiro projeta um fluxo de ingestão e transformação com dependências entre tarefas. Sobre os conceitos fundamentais do Airflow, assinale a alternativa correta:

A) Uma DAG (*Directed Acyclic Graph*) permite ciclos infinitos entre tarefas para reprocessamento contínuo.  
B) Uma DAG define o grafo direcionado acíclico de dependências e agendamento entre tarefas (*Tasks*), sendo boa prática que o Airflow atue como **orquestrador** (acionando Spark, SQL ou APIs externas) e não como motor de processamento pesado de grandes volumes de dados em memória nos próprios *workers*.  
C) O conceito de *backfill* impede a reexecução de datas históricas anteriores à criação da DAG.  
D) O Airflow substitui completamente bancos de dados relacionais e armazenamento de objetos.  
E) XComs foram projetados para transferir DataFrames de dezenas de gigabytes diretamente pelo banco de metadados do Airflow.
---

### Questão 03 (Integração via APIs REST e Formatos de Dados)
Ao projetar a ingestão de dados regulatórios externos via **APIs REST**, um engenheiro precisa garantir resiliência contra instabilidades transitórias e respeito aos limites do provedor.

Assinale a combinação de boas práticas tecnicamente adequada:

A) Implementar paginação controlada, *timeouts* explícitos, retentativas com *exponential backoff* (e *jitter*) para erros transitórios (429/5xx), controle de *rate limit* e validação de esquema (ex.: JSON Schema) antes de persistir em Parquet.  
B) Ignorar códigos HTTP `429 Too Many Requests` e `503 Service Unavailable`, disparando requisições em laço infinito sem pausa.  
C) Converter respostas JSON compactas em arquivos XML sem compressão para reduzir espaço em disco.  
D) Usar método HTTP `DELETE` para consultar páginas de dados sem efeitos colaterais.  
E) Armazenar chaves de API diretamente em texto claro no código-fonte versionado no Git.
---

### Questão 04 (Streaming, Mensageria e Apache Kafka)
Uma aplicação de monitoramento de transações financeiras precisa distribuir o mesmo fluxo de eventos em tempo real para **três consumidores independentes**: (1) motor antifraude, (2) atualização de dashboard operacional e (3) arquivamento no Lakehouse.

No **Apache Kafka**, o padrão arquitetural que permite que os três sistemas consumam o mesmo tópico de forma independente, cada um mantendo seu próprio ponteiro de leitura (*offset*), é:

A) criar uma fila ponto-a-ponto que apaga a mensagem assim que o primeiro consumidor a lê.  
B) duplicar o banco transacional inteiro três vezes via FTP.  
C) desativar o controle de *offsets* para ler sempre a mesma mensagem repetidamente.  
D) configurar cada um dos três sistemas em um **Consumer Group distinto** inscrito no mesmo tópico, explorando o modelo *publish-subscribe* com retenção persistente em log.  
E) colocar todos os três sistemas dentro do mesmo *Consumer Group*.
---

### Questão 05 (Apache Spark — Particionamento e *Data Skew*)
Um job PySpark que executa um `join` entre a tabela `TRANSACOES` (5 bilhões de linhas) e `CADASTRO_CLIENTES` (200 milhões de linhas) apresenta 199 tarefas finalizando em 10 segundos e **uma única tarefa** travada por 40 minutos até gerar erro `OutOfMemoryError` no *executor*.

O fenômeno descrito e uma técnica válida para mitigá-lo no Apache Spark são, respectivamente:

A) Excesso de *broadcast join*; reduzir a memória dos *executors* pela metade.  
B) Concorrência ACID; diminuir o número de partições para 1 (`coalesce(1)`).  
C) *Data skew* (desbalanceamento severo de chaves de particionamento no *shuffle*, ex.: grande concentração de valores `NULL` ou de uma única instituição gigante); mitigar com **Adaptive Query Execution (AQE)** para divisão de partições enviesadas, filtragem prévia de chaves nulas ou técnica de *salting*.  
D) Falha do formato Parquet; converter os dados para CSV.  
E) *Lazy evaluation*; desativar o otimizador Catalyst.
---

### Questão 06 (Apache Spark — `repartition()` vs. `coalesce()`)
Ao gravar o resultado final de um processamento no Spark em armazenamento de objetos, um engenheiro deseja **reduzir** o número de partições de 2.000 para 20 para evitar o problema de "muitos arquivos pequenos" (*small files problem*), minimizando o custo de rede (*shuffle*).

A operação mais eficiente para reduzir partições sem disparar um *shuffle* completo (quando não há necessidade de rebalanceamento perfeito) é:

A) `persist(DISK_ONLY)` sem alterar o número de partições.  
B) `cache()` seguido de `collect()` no *driver*.  
C) `coalesce(20)`, que combina partições existentes localmente nos *executors* evitando *shuffle* completo (embora possa gerar partições de tamanhos desiguais se os dados estiverem enviesados).  
D) `repartition(20)` com *full shuffle* obrigatório.  
E) `crossJoin()` com uma tabela de 20 linhas.
---

### Questão 07 (Ecossistema Hadoop — HDFS, YARN e Hive)
Sobre os componentes clássicos do ecossistema **Apache Hadoop** cobrados no edital:

A) o **HDFS** é o gerenciador de recursos do cluster; o **YARN** é o sistema de arquivos distribuído; e o **Hive** é um barramento de *streaming* em tempo real.  
B) o **MapReduce** processa dados exclusivamente em memória RAM, sendo mais rápido que o Spark em algoritmos iterativos de Machine Learning.  
C) o **Hive** elimina a necessidade de qualquer motor de execução subjacente (como Tez, Spark ou MapReduce).  
D) o **HDFS** foi projetado para atualizações aleatórias de milissegundos (*random writes*) em arquivos de poucos kilobytes.  
E) o **HDFS** provê armazenamento distribuído tolerante a falhas por replicação de blocos; o **YARN** gerencia e agenda recursos computacionais (CPU/memória) do cluster; e o **Hive** fornece uma camada de abstração SQL (HiveQL) e catálogo de metadados (*Metastore*) sobre grandes volumes armazenados no cluster.
---

### Questão 08 (DataOps, Reconciliação e Resiliência)
Em um pipeline regulatório que transfere saldos contábeis diários de um sistema legado para o Lakehouse, o auditor exige garantias de que nenhum registro foi perdido ou corrompido durante a extração e carga.

O controle de engenharia de dados que verifica sistematicamente a correspondência entre origem e destino (contagem de registros, somatórios de controle/hash e valores financeiros totais) é denominado:

A) *schema drift*.  
B) *overfitting* de pipeline.  
C) virtualização de rede.  
D) compactação *gzip*.  
E) reconciliação de dados (*data reconciliation*).
---

### Questão 09 (Computação em Nuvem — Modelos e Serverless)
Ao arquitetar soluções analíticas em nuvem, uma equipe avalia serviços gerenciados e computação **serverless** (como funções sob demanda ou motores SQL *serverless*).

A característica definidora do modelo **serverless** e um risco relevante a gerenciar no setor público são, respectivamente:

A) custo fixo mensal independente do volume de consultas; impossibilidade de escalar automaticamente.  
B) abstração do provisionamento de servidores com elasticidade automática e cobrança proporcional ao consumo efetivo; risco de *vendor lock-in* (baixa portabilidade), latência de *cold start* e necessidade de governança de custos (FinOps) contra consultas mal otimizadas.  
C) execução exclusiva em data center local sem conexão à internet; risco de falta de espaço em fita.  
D) gestão manual de sistemas operacionais e patches pelo cliente; risco de subutilização de servidores físicos comprados.  
E) incompatibilidade total com controle de acesso IAM e criptografia.
---

### Questão 10 (Batch vs. Streaming — Semântica de Entrega)
Em sistemas distribuídos de *streaming* de dados financeiros, a diferença entre as garantias de entrega **at-most-once**, **at-least-once** e **exactly-once** é:

A) *at-most-once* garante zero duplicação e zero perda de mensagens em qualquer falha de rede.  
B) *at-least-once* descarta automaticamente mensagens atrasadas sem reprocessamento.  
C) não há diferença prática entre as três garantias em pipelines financeiros.  
D) *at-most-once* evita duplicatas mas pode perder mensagens; *at-least-once* evita perdas mas pode entregar duplicatas (exigindo consumidores idempotentes); e *exactly-once* garante semanticamente que cada evento produza efeito exatamente uma única vez no estado final (ao custo de maior complexidade/coordenação).  
E) *exactly-once* é obtido simplesmente desativando confirmações (*acks*) no produtor Kafka.
---

## Parte II — Questão Discursiva (Até 30 linhas | 20 pontos)

**Enunciado:**  
Um pipeline diário em **Apache Spark** orquestrado pelo **Apache Airflow** processa 4 bilhões de eventos de pagamentos em nuvem. Recentemente, a operação sofreu três incidentes recorrentes: (1) lentidão extrema e falhas de memória em *joins* com concentração de registros em 3 grandes bancos; (2) duplicidade de registros quando a DAG falha no meio e dispara *retry*; e (3) atrasos na detecção de queda abrupta no volume de arquivos enviados por uma instituição.

Como Auditor de Inteligência de Dados, proponha um plano técnico estruturado para sanar os três problemas:
1. **Otimização do processamento Spark (7 pontos):** explique o diagnóstico de *data skew* e *shuffle* e apresente pelo menos duas técnicas de mitigação (ex.: AQE, *broadcast join* para dimensões pequenas, *salting* e particionamento adequado em Parquet).
2. **Idempotência e resiliência na orquestração (7 pontos):** descreva como redesenhar a DAG no Airflow e a gravação no destino para garantir execuções idempotentes, *backfills* seguros e controle de *retries*.
3. **Observabilidade e reconciliação (6 pontos):** defina métricas, alertas e validações automáticas (volume, *freshness*, esquema e reconciliação financeira) para detectar falhas silenciosas antes do consumo analítico.

---

## Parte III — Gabarito Comentado e Espelho da Discursiva

| Questão | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Resposta** | **A** | **B** | **A** | **D** | **C** | **C** | **E** | **E** | **B** | **D** |

- **01 — A:** ELT explora a elasticidade do Lakehouse/DW em nuvem, acelera ingestão *raw* e facilita reprocessamento. (Atenção: para dados altamente sigilosos, pode-se aplicar mascaramento antes da carga se exigido por política).
- **02 — B:** Airflow é orquestrador (DAG acíclica), não motor de Big Data; XComs servem apenas para pequenos metadados.
- **03 — A:** Paginação, *timeouts*, *exponential backoff + jitter*, *rate limiting* e validação de esquema são o padrão ouro em ingestão REST.
- **04 — D:** Múltiplos *Consumer Groups* leem o mesmo tópico de forma independente com seus próprios *offsets*.
- **05 — C:** 199 tasks rápidas e 1 travada com OOM = assinatura clássica de *data skew* no *shuffle*. Mitiga-se com AQE, filtragem de nulos ou *salting*.
- **06 — C:** `coalesce()` reduz partições evitando *full shuffle*; `repartition()` sempre faz *full shuffle*.
- **07 — E:** HDFS = armazenamento distribuído; YARN = gerenciador de recursos; Hive = camada SQL + Metastore.
- **08 — E:** Conferência de contagens, somatórios e hashes entre origem e destino é reconciliação de dados.
- **09 — B:** Serverless = elasticidade automática e pagamento por uso, com trade-offs de *vendor lock-in*, *cold start* e governança de custos (FinOps).
- **10 — D:** Definição exata das três semânticas de entrega em sistemas distribuídos.

### Espelho da Discursiva (20 pontos)
- **Item 1 (7 pts):** Diagnóstico de *data skew* (desbalanceamento de chaves no *shuffle*) (2,5 pts); duas ou mais mitigações corretas: AQE (*skew join optimization*), *broadcast join* quando uma tabela for pequena, *salting* de chaves quentes e escrita particionada em Parquet evitando *small files* (4,5 pts).
- **Item 2 (7 pts):** Desenho idempotente: escrita atômica por partição de data (`INSERT OVERWRITE` / `MERGE` em Delta/Iceberg), isolamento da lógica por `execution_date`/`logical_date`, separação de tarefas atômicas na DAG e política de *retries* com *backoff* e *backfill* determinístico (7 pts).
- **Item 3 (6 pts):** Pilares de observabilidade: monitoramento de *freshness* (SLA de chegada), anomalias de volume (queda abrupta por instituição), validação de esquema e reconciliação de contagens/valores com alertas automatizados e *circuit breaker* (impedir publicação de dados corrompidos) (6 pts).
