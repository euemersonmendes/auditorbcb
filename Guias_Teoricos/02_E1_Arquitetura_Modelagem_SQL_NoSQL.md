# Guia Teórico 02 — E1: Fundamentos, Arquitetura, Modelagem e Bancos de Dados
**Peso na Prova:** 10 questões (11,1% da Objetiva — **Tier S**) + Alta incidência na Discursiva  
**Tópicos Cobertos:** E1.01 a E1.08 do Edital Verticalizado

---

## 1. Fundamentos e Tipologia de Dados (E1.01)

### 1.1 Pirâmide DIKW + Evidência e Inteligência
- **Dado:** fato bruto isolado, sem contexto (`"12.5"`, `"01/03/2027"`).
- **Informação:** dado processado e contextualizado (*"Taxa Selic em 12,5% a.a."*).
- **Conhecimento:** informação assimilada com padrões, regras e experiência para explicar relações.
- **Evidência:** informação/análise verificável e auditável que sustenta ou refuta uma hipótese.
- **Inteligência:** conhecimento acionável aplicado à tomada de decisão estratégica ou operacional.

### 1.2 Formatos e Categorias Funcionais
- **Estruturados:** esquema rígido tabular (bancos relacionais, CSV bem definido).
- **Semiestruturados:** autodescritivos com tags/hierarquia flexível (JSON, XML, YAML, logs estruturados).
- **Não estruturados:** sem esquema predefinido (PDFs, atas do Copom, e-mails, áudios, imagens).
- **Classificação funcional no Edital:**
  - *Cadastrais:* atributos de entidades (CPF/CNPJ, razão social).
  - *Transacionais:* eventos operacionais contínuos (transferência Pix, pagamento, registro de contrato).
  - *Analíticos:* consolidados/agregados para suporte à decisão (séries históricas, cubos).
  - *Geoespaciais:* geometrias, coordenadas (`POINT`, `POLYGON`), índices espaciais (R-Tree/GiST).
  - *Temporais:* validade temporal, bi-temporais (`valid_time` vs. `transaction_time`), séries temporais.
  - *Mestres (Master Data):* entidades centrais compartilhadas entre sistemas (Instituição Financeira, Cliente, Produto).
  - *De Referência (Reference Data):* domínios padronizados/tabelas de código (UF, moedas ISO 4217, CNAE, COSIF).

---

## 2. Ciclo de Vida, Fontes e Metadados (E1.02)
- **Fases do Ciclo de Vida (DAMA-DMBOK):** Planejamento/Criação → Aquisição/Ingestão → Armazenamento/Manutenção → Processamento/Uso → Compartilhamento → Retenção/Arquivamento → Descarte/Expurgo seguro.
- **Fontes e Classificação de Acesso:**
  - *Dados abertos:* legíveis por máquina, formato não proprietário, licença livre e sem restrição discriminatória (ex.: Dados Abertos BCB / SGS).
  - *Dados públicos vs. Acesso restrito:* atenção à LAI (Lei nº 12.527/2011) e sigilos legais (sigilo bancário LC 105/2001, sigilo fiscal, dados pessoais LGPD).
- **Metadados ("dados sobre dados"):**
  - *Negócio:* glossário de termos, regras de cálculo de KPIs, dono do dado (*Data Owner*), políticas de uso.
  - *Técnicos:* esquemas, tipos de dados, chaves, particionamento, tabelas, contratos de API.
  - *Operacionais:* histórico de execução de jobs, volumetria, tempos de carga, SLAs, logs de erro.
- **Catálogo, Glossário, Dicionário e Linhagem:**
  - *Catálogo de Dados:* inventário pesquisável de ativos de dados (metadados técnicos + negócio + governança).
  - *Glossário de Negócios:* linguagem comum padronizada (evita que duas áreas calculem "Inadimplência" diferente).
  - *Dicionário de Dados:* detalhamento estrutural campo a campo (nome, tipo, tamanho, restrições, domínio).
  - *Linhagem (Lineage), Proveniência e Auditabilidade:* rastreia origem → transformações → destino (impacto de mudanças e rastreabilidade regulatória).

---

## 3. Arquiteturas de Dados e Paradigmas de Armazenamento (E1.03)

| Arquitetura | Estrutura & Dados | Pontos Fortes | Limitações / Quando Usar |
| :--- | :--- | :--- | :--- |
| **Data Warehouse (DW)** | Dados estruturados, *schema-on-write*, modelagem dimensional | Alta performance SQL/BI, governança e consistência ACID | Custo elevado para grandes volumes não estruturados e baixa flexibilidade para ML |
| **Data Mart** | Subconjunto temático de um DW (ex.: Supervisão de Crédito) | Foco departamental, entregas ágeis | Risco de silos se construído sem barramento conformado (Bus Matrix) |
| **Data Lake** | Armazenamento de objetos barato, todos formatos, *schema-on-read* | Escala massiva, baixo custo, suporta ML/IA e dados não estruturados | Risco de virar *Data Swamp* sem catálogo, ACID ou governança |
| **Data Lakehouse** | Armazenamento aberto (Parquet) + camada transacional aberta (**Delta Lake / Apache Iceberg / Hudi**) | **Transações ACID**, *time travel*, *schema enforcement/evolution*, unifica BI + ML sem duplicação | Requer maturidade de engenharia e governança de metadados |
| **Data Mesh** | Paradigma sociotécnico descentralizado (não é uma ferramenta única!) | Escala organizacional com 4 princípios: (1) **Domínios** donos dos dados; (2) **Dados como Produto**; (3) **Plataforma Self-Serve**; (4) **Governança Computacional Federada** | Alta complexidade cultural; desaconselhado para equipes muito pequenas |

- **OLTP vs. OLAP:**
  - *OLTP (Transacional):* muitas escritas curtas concorrentes, 3FN, índices B-Tree, baixa latência, alta integridade ACID.
  - *OLAP (Analítico):* poucas escritas em lote/streaming e leituras pesadas com agregações, armazenamento colunar, modelagem dimensional (Estrela).
- **Arquiteturas Híbridas e em Nuvem:** combinação de *on-premises* (sistemas legados ou sigilo crítico) com nuvem (elasticidade analítica) via conectores seguros, VPN/interconexão privada e governança unificada.

---

## 4. Modelagem Conceitual, Lógica, Física e Normalização (E1.04)
- **Níveis de Modelagem:**
  1. *Conceitual (MER / Peter Chen):* independente de SGBD; entidades, atributos (simples, composto, multivalorado, derivado), relacionamentos, cardinalidades `(1:1, 1:N, N:M)` e participação (total/parcial).
  2. *Lógica:* adapta ao paradigma relacional (chaves primárias PK, estrangeiras FK, restrições de integridade referencial `ON DELETE CASCADE/RESTRICT/SET NULL`, resolução de N:M via tabela associativa).
  3. *Física:* específica do SGBD (tipos concretos `NUMERIC(18,2)`, índices, `TABLESPACE`, particionamento, compressão).
- **Formas Normais (Armadilhas Clássicas FGV):**
  - **1FN:** Todos os atributos são **atômicos** (sem grupos repetitivos ou colunas multivaloradas).
  - **2FN:** Está na 1FN + **sem dependência funcional parcial** (todo atributo não chave depende da **chave primária inteira**; só pode haver violação de 2FN se a PK for **composta**!).
  - **3FN:** Está na 2FN + **sem dependência funcional transitiva** entre atributos não chave (`PK → A → B`).
  - **BCNF (Boyce-Codd):** Todo determinante funcional deve ser uma **superchave** (resolve casos residuais com múltiplas chaves candidatas sobrepostas).
  - **4FN:** Sem dependências **multivaloradas** independentes.
- **Desnormalização:** introdução controlada de redundância no DW/OLAP ou em consultas críticas de leitura para reduzir `JOIN`s e ganhar performance (trocando espaço e complexidade de atualização por velocidade de leitura).

---

## 5. Modelagem Dimensional e SCD (E1.05)
- **Tabela Fato:** armazena métricas/eventos numéricos (granulares!) e FKs das dimensões.
  - *Medidas Aditivas:* somam-se por todas as dimensões (`valor_credito`).
  - *Semiaditivas:* somam-se por algumas dimensões, mas **não pelo tempo** (`saldo_conta` → usa média ou último valor no tempo!).
  - *Não Aditivas:* não podem ser somadas diretamente (`taxa_juros`, `percentual` → recalcular via razão dos numeradores/denominadores!).
  - *Fato sem Fato (Factless Fact Table):* registra apenas ocorrência de evento ou cobertura sem métrica numérica.
- **Esquema Estrela (*Star Schema*) vs. Floco de Neve (*Snowflake*):**
  - *Estrela:* dimensões desnormalizadas ligadas diretamente à Fato → menos `JOIN`s, consultas mais rápidas, padrão ouro em BI/Power BI.
  - *Floco de Neve:* dimensões normalizadas em subdimensões → economiza espaço, reduz redundância na dimensão, mas aumenta `JOIN`s.
- **Dimensões Lentamente Mutáveis (*Slowly Changing Dimensions* — SCD):**
  - *Tipo 0:* valor nunca muda (fixo).
  - *Tipo 1:* sobrescreve o valor antigo (**perde histórico**).
  - *Tipo 2:* **cria nova linha** com nova *surrogate key* (SK), preservando histórico com `dt_inicio`, `dt_fim` e `fl_ativo`. (**Mais cobrado pela FGV!**)
  - *Tipo 3:* adiciona coluna na mesma linha (`valor_anterior`, `valor_atual`) — histórico limitado.
  - *Tipo 4:* tabela separada de histórico (mini-dimensão).

---

## 6. Bancos Relacionais, NoSQL, Transações e Índices (E1.06–E1.07)

### 6.1 Categorias NoSQL do Edital
1. **Documentos** (*MongoDB, CouchDB*): JSON/BSON flexível; ideal para cadastros polimórficos e catálogos.
2. **Chave-Valor** (*Redis, DynamoDB*): lookup ultra-rápido $O(1)$ por chave; cache, sessões, contadores em tempo real.
3. **Colunar / Wide-Column** (*Cassandra, HBase*): particionamento distribuído massivo, escrita intensa e consultas por faixa de coluna.
4. **Grafos** (*Neo4j, Amazon Neptune*): nós, arestas e propriedades; **imbatível em travessias profundas** (5–8 saltos em redes de lavagem de dinheiro, sócios ocultos, detecção de fraude).
5. **Séries Temporais** (*InfluxDB, TimescaleDB*): otimizado para ingestão contínua indexada por timestamp, compressão delta e agregações em janelas de tempo.
6. **Distribuídos / Em Memória:** *In-memory* (Redis/SAP HANA) para latência submilissegundo; *NewSQL / Distribuídos* (CockroachDB, Spanner) combinam escalabilidade horizontal com transações ACID globais.

### 6.2 ACID, Níveis de Isolamento e Concorrência
- **ACID:** **A**tomicidade (tudo ou nada), **C**onsistência (preserva restrições/regras), **I**solamento (execução concorrente equivalente à serial), **D**urabilidade (persistido após commit mesmo após queda, via WAL).
- **Fenômenos vs. Níveis ANSI SQL:**

| Nível de Isolamento | Dirty Read (lê não comitado) | Non-Repeatable Read (linha alterada entre 2 leituras) | Phantom Read (novas linhas surgem no mesmo `WHERE`) |
| :--- | :---: | :---: | :---: |
| **READ UNCOMMITTED** | Pode ocorrer | Pode ocorrer | Pode ocorrer |
| **READ COMMITTED** *(padrão PostgreSQL/Oracle)* | **Evita** | Pode ocorrer | Pode ocorrer |
| **REPEATABLE READ** *(padrão MySQL InnoDB)* | **Evita** | **Evita** | Pode ocorrer *(ANSI; InnoDB evita com gap locks)* |
| **SERIALIZABLE** | **Evita** | **Evita** | **Evita** |

- **MVCC (*Multi-Version Concurrency Control*):** leitores não bloqueiam escritores e escritores não bloqueiam leitores (usado em PostgreSQL/Oracle).
- **Deadlock:** espera circular entre duas transações por bloqueios (`T1` segura X e pede Y; `T2` segura Y e pede X) → resolvido pelo SGBD abortando uma transação (*vítima*) e fazendo *rollback*.
- **Índices e Particionamento:**
  - *B-Tree:* padrão versátil; excelente para igualdade, ordenação e faixas (`>`, `<`, `BETWEEN`, `LIKE 'ABC%'`).
  - *Hash:* apenas igualdade exata (`=`), não suporta faixas nem ordenação.
  - *Bitmap:* excelente para **baixa cardinalidade** com múltiplos filtros `AND/OR` em **OLAP**; péssimo em OLTP concorrente (bloqueia grande bloco de linhas na escrita).
  - *Particionamento:* *Horizontal* (por faixa de data/lista/hash — gera *partition pruning* ignorando partições fora do filtro) vs. *Vertical* (separa colunas menos acessadas ou muito largas).

---

## 7. SQL Completo & Otimização de Consultas (E1.08)

- **Subconjuntos SQL:**
  - **DDL:** `CREATE`, `ALTER`, `DROP`, `TRUNCATE` *(DDL ou DML especial: não dispara triggers de linha em vários SGBDs e é muito mais rápido que `DELETE` sem `WHERE`)*.
  - **DML:** `INSERT`, `UPDATE`, `DELETE`, `MERGE`.
  - **DQL:** `SELECT`.
  - **DCL:** `GRANT`, `REVOKE`. *(TCL: `COMMIT`, `ROLLBACK`, `SAVEPOINT`)*.
- **Ordem LÓGICA de Execução (Fundamental para acertar questões FGV!):**
  `FROM / JOIN` → `WHERE` → `GROUP BY` → `HAVING` → `SELECT` *(inclui Window Functions)* → `DISTINCT` → `ORDER BY` → `LIMIT / OFFSET`.
  - *Por que importa?* Um alias criado no `SELECT` **não** pode ser usado no `WHERE` nem no `GROUP BY` (padrão ANSI), mas **pode** no `ORDER BY`.
- **Armadilhas Clássicas FGV em SQL:**
  1. **Filtro da tabela da direita no `WHERE` de um `LEFT JOIN`:** transforma o `LEFT JOIN` em `INNER JOIN` (pois linhas sem match têm `NULL` à direita, e `NULL = X` avalia para `UNKNOWN`, descartado pelo `WHERE`). Solução: mova a condição para o `ON`.
  2. **`NULL` em expressões e `NOT IN`:** qualquer comparação com `NULL` resulta em `UNKNOWN`. Se uma subconsulta `NOT IN (SELECT col FROM T)` contiver **um único `NULL`**, `NOT IN` retorna **vazio (0 linhas)**! Prefira `NOT EXISTS`.
  3. **`COUNT(*)` vs. `COUNT(col)`:** `COUNT(*)` conta todas as linhas (inclui `NULL`s); `COUNT(col)` ignora `NULL`s.
- **CTEs e Funções de Janela:**
```sql
WITH ranking_bancos AS (
    SELECT
        id_banco,
        dt_op,
        valor,
        SUM(valor) OVER (
            PARTITION BY id_banco
            ORDER BY dt_op
            ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
        ) AS saldo_acumulado,
        ROW_NUMBER() OVER (PARTITION BY id_banco ORDER BY valor DESC) AS rn,
        RANK()       OVER (PARTITION BY id_banco ORDER BY valor DESC) AS rnk,
        DENSE_RANK() OVER (PARTITION BY id_banco ORDER BY valor DESC) AS drnk,
        LAG(valor, 1)  OVER (PARTITION BY id_banco ORDER BY dt_op) AS valor_anterior
    FROM operacoes
)
SELECT * FROM ranking_bancos WHERE drnk <= 3;
```
  - `ROW_NUMBER`: `1, 2, 3, 4` (desempate único).
  - `RANK`: `1, 1, 3, 4` (pula posições no empate).
  - `DENSE_RANK`: `1, 1, 2, 3` (não pula posições).
  - `WITH RECURSIVE`: ideal para hierarquias organizacionais e cadeias societárias/acionárias.
- **Operadores de Conjunto:** `UNION` (remove duplicatas → exige *sort/hash*), `UNION ALL` (mantém tudo → **muito mais rápido**), `INTERSECT`, `EXCEPT`/`MINUS`.
- **Otimização e Planos de Execução (`EXPLAIN` / `EXPLAIN ANALYZE`):**
  - **SARGable (*Search ARGument ABLE*):** nunca envolva coluna indexada em função no `WHERE`!
    - ❌ `WHERE YEAR(dt_op) = 2026` (força *Full Table Scan*).
    - ✅ `WHERE dt_op >= '2026-01-01' AND dt_op < '2027-01-01'` (permite *Index Seek* + *Partition Pruning*).
  - ❌ `WHERE nome LIKE '%CENTRAL'` (coringa no início inviabiliza B-Tree padrão).
  - *Covering Index:* índice que contém todas as colunas da consulta (evita acesso à tabela — *Index-Only Scan*).
