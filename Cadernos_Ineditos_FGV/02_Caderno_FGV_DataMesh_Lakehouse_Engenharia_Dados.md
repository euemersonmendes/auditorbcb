# Caderno Inédito Estilo FGV — 02
## Data Mesh, Lakehouse, Engenharia de Dados, Spark, Kafka e SQL Avançado (E1 + E3)
**Concurso:** Auditor do Banco Central do Brasil (Edital nº 01/2026) — Perfil 3: Inteligência de Dados  
**Formato:** 10 Questões Objetivas (A–E) + 1 Questão Discursiva (até 30 linhas / 20 pontos)  
**Instrução:** Resolva primeiro sem consultar o gabarito comentado ao final do arquivo.

---

## Parte I — Questões Objetivas

### Questão 01 (Data Lake, Data Warehouse e Lakehouse)
Uma instituição financeira mantém um Data Lake em armazenamento de objetos para ingestão barata de arquivos brutos (JSON, CSV e Parquet) e um Data Warehouse corporativo separado para consultas BI estruturadas, enfrentando duplicação de dados, altos custos de sincronização e inconsistências entre os dois ambientes.

Ao migrar para uma arquitetura **Data Lakehouse** (com formatos abertos de tabela como Delta Lake ou Apache Iceberg), o principal ganho estrutural obtido é:

A) restringir a ingestão apenas a dados estruturados em formato CSV sem compressão.  
B) substituir completamente o armazenamento de objetos por bancos relacionais monolíticos em memória.  
C) impedir o processamento distribuído em lote, operando exclusivamente em modo transacional OLTP.  
D) eliminar a necessidade de qualquer camada de governança, catálogo ou controle de acesso sobre os arquivos armazenados.  
E) incorporar transações ACID, controle de versão (*time travel*), evolução de esquema (*schema enforcement/evolution*) e desempenho analítico diretamente sobre o armazenamento aberto do Data Lake, unificando cargas de BI e Ciência de Dados.
---

### Questão 02 (Princípios do Data Mesh)
Ao diagnosticar gargalos em uma equipe centralizada de Engenharia de Dados que não conseguia atender às demandas analíticas de dez departamentos distintos (Supervisão, Câmbio, Pix, Política Monetária etc.), o arquiteto chefe propôs a adoção gradual de **Data Mesh**.

Assinale a alternativa que apresenta corretamente os quatro princípios fundacionais do Data Mesh:

A) Monólito analítico único; modelo estrela obrigatório; carga *batch* noturna; e catálogo proprietário fechado.  
B) Separação física entre dados quentes e frios; eliminação de APIs REST; uso obrigatório de bancos em grafos; e desnormalização total.  
C) Replicação síncrona mestre-escravo; eliminação de metadados de negócio; pipelines exclusivamente em *streaming*; e auditoria apenas *ex post*.  
D) Propriedade descentralizada orientada a domínios; dados como produto (*data as a product*); plataforma de dados de autoatendimento (*self-serve data platform*); e governança computacional federada.  
E) Centralização absoluta de ETL; normalização em 5FN; armazenamento exclusivo em HDFS; governança manual por planilhas.
---

### Questão 03 (Modelagem Dimensional — Dimensões Lentamente Mutáveis / SCD)
Em um Data Warehouse de supervisão bancária, a dimensão `DIM_INSTITUICAO` armazena o segmento prudencial (`S1` a `S5`) de cada banco. O auditor precisa que consultas históricas de balancetes de 2024 continuem refletindo o segmento que o banco possuía em 2024, enquanto consultas de 2026 reflitam o novo segmento após reclassificação, preservando todo o histórico de mudanças.

A técnica de *Slowly Changing Dimension* (SCD) adequada a esse requisito é:

A) SCD Tipo 0 (atributo fixo sem atualização).  
B) SCD Tipo 1 (sobrescrita direta do valor antigo sem histórico).  
C) Remoção da tabela de dimensão e armazenamento do segmento apenas como texto livre na tabela fato.  
D) SCD Tipo 3 sem controle temporal, mantendo apenas a data da última carga.  
E) SCD Tipo 2 (criação de novo registro na dimensão com chave substituta — *surrogate key* — e colunas de vigência `data_inicio`, `data_fim` e indicador de registro atual).
---

### Questão 04 (ETL vs. ELT e CDC)
Um pipeline precisa replicar alterações contínuas de um sistema transacional crítico de registro de garantias para o ambiente analítico em nuvem com baixa latência e mínimo impacto de leitura (`SELECT *`) sobre o banco de origem.

A estratégia mais indicada para captura de alterações e integração nesse cenário é:

A) *Change Data Capture* (CDC) baseado na leitura do log de transações do banco de origem (ex.: WAL/binlog), integrado a um fluxo ELT ou *streaming*.  
B) Execução de `DELETE` seguido de `INSERT` em toda a base analítica a cada cinco minutos.  
C) Criação de gatilhos (*triggers*) síncronos no banco transacional que realizam agregações analíticas pesadas antes de confirmar cada transação do cliente.  
D) *Full load* horário via varredura completa das tabelas transacionais em horário comercial.  
E) Exportação manual diária de arquivos XML por e-mail corporativo.
---

### Questão 05 (Orquestração, Idempotência e Apache Airflow)
Um engenheiro desenvolveu uma DAG no Apache Airflow que carrega diariamente os dados de liquidação financeira para uma partição por data (`dt_ref`). Em um dia de instabilidade de rede, a tarefa falhou após inserir metade dos registros e foi reexecutada automaticamente (*retry*), resultando em registros duplicados na tabela de destino.

Esse incidente evidencia a ausência de uma propriedade fundamental em engenharia de pipelines de dados:

A) consistência eventual em camada física.  
B) balanceamento de carga DNS.  
C) idempotência — a garantia de que reexecutar o pipeline para o mesmo intervalo/partição produz exatamente o mesmo estado final no destino, sem duplicações (ex.: sobrescrita atômica da partição ou *upsert/merge*).  
D) avaliação preguiçosa (*lazy evaluation*).  
E) normalização de Boyce-Codd.
---

### Questão 06 (Apache Kafka e Processamento de Eventos)
Em um barramento de eventos baseado em **Apache Kafka** utilizado para monitorar transações de pagamentos instantâneos, o tópico `pagamentos_pix` foi configurado com 12 partições e consumido por um *consumer group* composto por 12 instâncias de um serviço de detecção de fraudes.

Sobre o comportamento do Kafka nesse cenário, é correto afirmar que:

A) o Kafka não suporta retenção configurável por tempo ou tamanho, operando apenas como fila efêmera em memória RAM.  
B) cada partição será atribuída a no máximo um consumidor dentro do mesmo *consumer group*, e a ordenação estrita das mensagens é garantida dentro de cada partição (podendo-se usar a chave do evento, como `id_conta`, para manter eventos correlatos na mesma partição).  
C) a ordenação estrita das mensagens é garantida globalmente entre todas as 12 partições simultaneamente, independentemente da chave de particionamento.  
D) assim que um consumidor lê uma mensagem, o Kafka a apaga fisicamente do disco no mesmo milissegundo, impedindo que outro *consumer group* a leia.  
E) adicionar mais 12 consumidores ao mesmo *consumer group* (totalizando 24) dobrará imediatamente o paralelismo de consumo sem aumentar o número de partições.
---

### Questão 07 (Apache Spark — Lazy Evaluation, Transformações e Shuffle)
Um cientista de dados executa um job em Apache Spark (PySpark) sobre 2 bilhões de registros de operações de crédito em formato Parquet. Ele aplica `filter()`, `select()`, `groupBy("uf").agg(sum("valor"))` e, por fim, `write.parquet(...)`.

Com base na arquitetura interna do Apache Spark, assinale a afirmação correta:

A) RDDs utilizam o otimizador Catalyst automaticamente, ao passo que DataFrames e Spark SQL não passam por otimização lógica de plano de execução.  
B) O *shuffle* no Spark elimina o custo de rede e I/O em disco, sendo sempre mais rápido do que um *broadcast join* com tabelas pequenas.  
C) Operações como `filter()` e `select()` são transformações estreitas (*narrow*), avaliadas de forma preguiçosa (*lazy evaluation*), enquanto `groupBy()` introduz uma transformação larga (*wide*) que exige *shuffle* (movimentação de dados pela rede entre partições), disparado apenas pela ação `write.parquet()`.  
D) Cada chamada a `filter()` e `select()` dispara imediatamente um job distribuído no cluster, materializando resultados intermediários em disco.  
E) O formato Parquet impede *predicate pushdown* e leitura colunar, obrigando o Spark a ler todas as colunas mesmo após um `select()`.
---

### Questão 08 (SQL Avançado — CTEs e Funções de Janela)
Considere a tabela `operacoes(id_op, id_banco, dt_op, valor)` em um SGBD relacional padrão ANSI SQL. Um auditor precisa listar, para cada banco, as operações ordenadas por data acompanhadas do **valor acumulado até aquela data** e do **ranking da operação dentro do respectivo banco** (da maior para a menor, sem pular posições em caso de empate).

Assinale a cláusula de função de janela (*window function*) que atende corretamente aos dois requisitos:

A) `SUM(valor) OVER (ORDER BY id_banco)` e `RANK() OVER (ORDER BY valor ASC)`.  
B) `SUM(valor) GROUP BY id_banco` e `ROW_NUMBER() OVER (ORDER BY valor DESC)`.  
C) `SUM(valor) HAVING id_banco = dt_op` e `DENSE_RANK() GROUP BY id_banco`.  
D) `SUM(valor) OVER (PARTITION BY id_banco ORDER BY dt_op)` e `DENSE_RANK() OVER (PARTITION BY id_banco ORDER BY valor DESC)`.  
E) `COUNT(valor) OVER (PARTITION BY dt_op)` e `NTILE(4) OVER (PARTITION BY id_banco ORDER BY valor DESC)`.
---

### Questão 09 (Bancos NoSQL e Escolha Tecnológica)
Um projeto de inteligência do BCB precisa identificar redes complexas de lavagem de dinheiro envolvendo múltiplas camadas de empresas de fachada, sócios em comum, transferências circulares e endereços compartilhados, realizando travessias de 5 a 8 saltos (*hops*) com baixa latência.

Qual categoria de banco de dados não relacional (NoSQL) é nativamente mais adequada a esse padrão de consulta?

A) Banco orientado a grafos (*graph database*).  
B) Banco de séries temporais (*time-series*).  
C) Banco chave-valor (*key-value*).  
D) Banco orientado a documentos.  
E) Banco colunar largo (*wide-column*).
---

### Questão 10 (Formatos de Dados e Observabilidade de Pipelines)
Ao redesenhar um lakehouse analítico em nuvem, a equipe decidiu converter arquivos brutos recebidos em CSV e JSON para **Apache Parquet** na camada curada, além de implementar práticas de observabilidade de dados.

A escolha do formato Parquet e a observabilidade de pipelines justificam-se, respectivamente, porque:

A) o Parquet só pode ser lido por bancos relacionais proprietários; e a observabilidade restringe-se ao uso de CPU do servidor.  
B) o Parquet é um formato orientado a colunas com compressão eficiente e *metadata/statistics* por bloco que aceleram varreduras analíticas e reduzem custos em nuvem; e a observabilidade monitora saúde do pipeline (atualidade/freshness, volume, esquema, distribuição e linhagem) para detectar falhas silenciosas rapidamente.  
C) o Parquet é um formato orientado a linhas sem suporte a compressão; e a observabilidade substitui completamente testes de qualidade de dados.  
D) o Parquet converte dados não estruturados automaticamente em SQL normalizado; e a observabilidade dispensa alertas e logs estruturados.  
E) o Parquet elimina a necessidade de particionamento de dados; e a observabilidade impede qualquer alteração de esquema na origem.
---

## Parte II — Questão Discursiva (Até 30 linhas | 20 pontos)

**Enunciado:**  
O Banco Central recebe diariamente bilhões de registros transacionais de instituições financeiras e sistemas de pagamentos, além de dados cadastrais e regulatórios mantidos por diferentes departamentos. A diretoria determinou a modernização da plataforma analítica para reduzir retrabalho, acelerar entregas de Ciência de Dados e garantir rastreabilidade regulatória.

Elabore uma proposta técnica objetiva contemplando:
1. **Arquitetura alvo (7 pontos):** justifique a adoção de uma arquitetura **Lakehouse** combinada a princípios selecionados de **Data Mesh** (como produtos de dados e governança federada), contrastando-a com o modelo tradicional separado de Data Lake + Data Warehouse.
2. **Ingestão, processamento e resiliência (7 pontos):** descreva como integrar dados em lote (*batch*) e tempo real (*streaming*), destacando o papel de ferramentas/conceitos como **CDC, Kafka, Spark, Airflow e Parquet**, além de **idempotência e observabilidade**.
3. **Qualidade, linhagem e controle de custos em nuvem (6 pontos):** apresente controles práticos de qualidade de dados, rastreabilidade de ponta a ponta (*data lineage*) e boas práticas de particionamento/FinOps para manter a operação sustentável.

---

## Parte III — Gabarito Comentado e Espelho da Discursiva

### Gabarito das Objetivas
| Questão | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Resposta** | **E** | **D** | **E** | **A** | **C** | **B** | **C** | **D** | **A** | **B** |

### Comentários
- **01 — E:** Lakehouse une o baixo custo e flexibilidade do armazenamento de objetos (Data Lake) com recursos de transação ACID, *schema enforcement*, *time travel* e performance de Data Warehouse.
- **02 — D:** Os 4 pilares clássicos de Zhamak Dehghani para Data Mesh são: (1) domínio como dono dos dados, (2) dados como produto, (3) plataforma de dados *self-serve* e (4) governança computacional federada.
- **03 — E:** SCD Tipo 2 preserva o histórico completo criando nova linha com *surrogate key* e datas de vigência. Tipo 1 sobrescreve e perde o histórico; Tipo 0 nunca atualiza.
- **04 — A:** CDC via log de transações (WAL/binlog) captura inserções/atualizações/exclusões de forma assíncrona com impacto mínimo no banco transacional de origem.
- **05 — C:** Idempotência assegura que reexecuções (*retries* ou *backfills*) gerem o mesmo resultado sem duplicidade.
- **06 — B:** No Kafka, ordem estrita só existe dentro de cada partição, e cada partição é consumida por no máximo 1 consumidor por *consumer group*. Mais consumidores que partições ficam ociosos.
- **07 — C:** `filter`/`select` são *narrow* e *lazy*; `groupBy` é *wide* e dispara *shuffle* quando a ação (`write.parquet`) é invocada. Parquet suporta leitura colunar e *predicate pushdown*.
- **08 — D:** `SUM(valor) OVER (PARTITION BY id_banco ORDER BY dt_op)` gera a soma acumulada por banco; `DENSE_RANK()` atribui posições sem pular números em caso de empate (diferente de `RANK()`, que pula, e `ROW_NUMBER()`, que desempata arbitrariamente).
- **09 — A:** Travessias profundas de relacionamentos (5 a 8 *hops*) em redes de lavagem de dinheiro são o caso clássico de bancos orientados a grafos.
- **10 — B:** Parquet é colunar, comprimido e traz estatísticas min/max por *row group* (ótimo para *predicate pushdown* e redução de custo de leitura em nuvem); observabilidade cobre *freshness*, volume, esquema, distribuição e linhagem.

### Espelho de Correção da Discursiva (20 pontos)
- **Item 1 (7 pts):** Explicar como o Lakehouse elimina duplicação e silos entre Data Lake e DW trazendo ACID e governança sobre formato aberto (3,5 pts); integrar princípios de Data Mesh: domínios responsáveis por seus produtos de dados com contratos/SLAs e governança computacional federada (3,5 pts).
- **Item 2 (7 pts):** Integrar *batch* (orquestrado via Airflow + processamento distribuído em Spark gravando em Parquet/camadas Bronze-Prata-Ouro) e *streaming* (CDC a partir de sistemas transacionais + Kafka para eventos de baixa latência) (4,5 pts); explicar idempotência em reprocessamentos e observabilidade (logs, métricas, alertas de atraso/volume/esquema) (2,5 pts).
- **Item 3 (6 pts):** Controles de qualidade (acurácia, completude, unicidade, validação automatizada em pipeline) e linhagem ponta a ponta para auditoria regulatória (3,5 pts); otimização de custos/FinOps em nuvem (particionamento adequado, compactação de arquivos pequenos, políticas de retenção/tiering e elasticidade/auto-scaling) (2,5 pts).
