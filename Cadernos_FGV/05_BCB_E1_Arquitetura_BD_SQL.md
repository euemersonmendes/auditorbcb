# Caderno 05 — `05_BCB_E1_Arquitetura_BD_SQL`
## Módulo II (E1): Fundamentos, Arquitetura, Modelagem e Bancos de Dados (10 questões na prova | Meta: 25q/semana)
**Filtro de referência:** Banca FGV | 2021–2026 | Nível Superior (TCU, CGU, CVM, STN, RFB, SEFAZ, Câmara, Senado)  
**Formato:** 10 Questões Objetivas inéditas estilo FGV + 1 Questão Discursiva (até 30 linhas / 20 pontos)  
**Instrução:** Resolva todas antes de consultar o gabarito comentado ao final.

---

## Parte I — Questões Objetivas

### Questão 01 (Normalização e Formas Normais)
Uma tabela `CONTRATO_CREDITO(id_contrato, id_cliente, nome_cliente, uf_cliente, id_produto, taxa_juros)` possui chave primária simples `id_contrato`. Sabe-se que `nome_cliente` e `uf_cliente` dependem funcionalmente de `id_cliente`, que não é chave candidata da tabela.

Essa tabela viola especificamente a:

A) Quarta Forma Normal (4FN), por dependência multivalorada independente.  
B) Terceira Forma Normal (3FN), por apresentar dependência funcional transitiva de atributos não chave em relação à chave primária (`id_contrato → id_cliente → nome_cliente, uf_cliente`).  
C) Forma Normal de Boyce-Codd exclusivamente, já que cumpre integralmente a 3FN.  
D) Primeira Forma Normal (1FN), por possuir atributos multivalorados.  
E) Segunda Forma Normal (2FN), por apresentar dependência funcional parcial em relação a uma chave composta.
---

### Questão 02 (Modelagem Dimensional — Estrela vs. Floco de Neve)
Ao comparar os esquemas **Estrela (*Star Schema*)** e **Floco de Neve (*Snowflake Schema*)** na modelagem dimensional de um Data Warehouse para consultas analíticas (OLAP) de alta performance:

A) o esquema Floco de Neve proíbe o uso de chaves substitutas (*surrogate keys*) nas dimensões.  
B) o esquema Estrela normaliza todas as tabelas de dimensão em múltiplas subdimensões, aumentando o número de junções (`JOIN`) necessárias.  
C) o esquema Estrela impede a inclusão de métricas numéricas aditivas na tabela fato.  
D) o esquema Estrela mantém dimensões desnormalizadas ligadas diretamente à tabela fato, simplificando consultas e reduzindo o número de junções, ao passo que o esquema Floco de Neve normaliza dimensões para economizar espaço e reduzir redundância, às custas de mais junções.  
E) ambos os esquemas são indicados exclusivamente para cargas transacionais OLTP de alta concorrência de escrita.
---

### Questão 03 (Transações, ACID e Níveis de Isolamento)
Em um SGBD relacional compatível com o padrão ANSI SQL, duas transações concorrentes $T_1$ e $T_2$ acessam a tabela `SALDOS`. A transação $T_1$ lê duas vezes o conjunto de registros que satisfazem `saldo > 100000` dentro da mesma transação e, na segunda leitura, surge uma nova linha inserida e confirmada (*committed*) por $T_2$ entre as duas consultas.

Esse fenômeno de concorrência denomina-se:

A) perda de atomicidade por falha de disco.  
B) *deadlock* circular.  
C) leitura suja (*dirty read*).  
D) leitura não repetível (*non-repeatable read*) de atualização em linha existente.  
E) leitura fantasma (*phantom read*).
---

### Questão 04 (Índices B-Tree, Bitmap e Particionamento)
Uma tabela analítica `LANCAMENTOS` contém 500 milhões de linhas e uma coluna `status_liquidacao` com apenas 4 valores distintos (`P`, `L`, `C`, `E`), frequentemente combinada em filtros `AND/OR` com outra coluna de baixa cardinalidade `tipo_operacao` em um ambiente de leitura intensiva (OLAP) com cargas em lote.

Qual estrutura de indexação é classicamente mais eficiente para colunas de baixa cardinalidade em consultas analíticas com múltiplos filtros booleanos?

A) Índice textual invertido (*full-text*) com tokenização semântica.  
B) Eliminação completa de índices e ordenação manual em memória a cada consulta.  
C) Índice *Bitmap*, pois permite operações bit a bit (`AND`/`OR`) muito rápidas em baixa cardinalidade (sendo, porém, inadequado para ambientes OLTP de alta concorrência de escrita).  
D) Índice Hash exclusivo em chave primária.  
E) Índice espacial R-Tree.
---

### Questão 05 (SQL — `WHERE` vs. `HAVING` e Agregações)
Considere a tabela `TRANSACOES(id_tx, id_banco, status, valor)`. Um auditor deseja obter os códigos dos bancos cuja soma de transações com `status = 'APROVADA'` ultrapasse R$ 1.000.000,00.

Assinale a consulta SQL sintática e semanticamente correta:

A) `SELECT id_banco, SUM(valor) FROM TRANSACOES GROUP BY status HAVING SUM(valor) > 1000000;`  
B) `SELECT id_banco, SUM(valor) FROM TRANSACOES WHERE SUM(valor) > 1000000 AND status = 'APROVADA' GROUP BY id_banco;`  
C) `SELECT DISTINCT id_banco FROM TRANSACOES WHERE valor > 1000000 GROUP BY id_tx;`  
D) `SELECT id_banco, SUM(valor) FROM TRANSACOES WHERE status = 'APROVADA' GROUP BY id_banco HAVING SUM(valor) > 1000000;`  
E) `SELECT id_banco, SUM(valor) FROM TRANSACOES HAVING status = 'APROVADA' GROUP BY id_banco WHERE SUM(valor) > 1000000;`
---

### Questão 06 (SQL — `LEFT JOIN` e Armadilha com `WHERE`)
Considere as tabelas `BANCOS(id_banco, nome)` e `MULTAS(id_multa, id_banco, ano, valor)`. Um analista executou:
```sql
SELECT b.nome, m.valor
FROM BANCOS b
LEFT JOIN MULTAS m ON b.id_banco = m.id_banco
WHERE m.ano = 2026;
```
Sobre o resultado dessa consulta, é correto afirmar que:

A) o filtro `WHERE m.ano = 2026` descarta as linhas em que `m.ano` é `NULL`, convertendo efetivamente o `LEFT JOIN` em um `INNER JOIN` (para preservar bancos sem multa em 2026, a condição `m.ano = 2026` deveria estar na cláusula `ON`).  
B) retornará exclusivamente os bancos que nunca receberam multas em nenhum ano.  
C) multiplicará os valores de multa pelo número total de bancos sem multa.  
D) causará erro de sintaxe, pois `LEFT JOIN` não aceita cláusula `WHERE`.  
E) retornará todos os bancos cadastrados, preenchendo `m.valor` com `NULL` para aqueles sem multa em 2026.
---

### Questão 07 (SQL — CTEs e Funções de Janela)
Sobre **Common Table Expressions (CTEs)** (`WITH ... AS (...)`) e funções de janela (*window functions*) em SQL moderno:

A) funções de janela não permitem a cláusula `PARTITION BY` combinada com `ORDER BY`.  
B) `LAG()` acessa valores de linhas futuras na partição, enquanto `LEAD()` acessa linhas anteriores.  
C) CTEs persistem fisicamente os dados no disco de forma permanente, dispensando o comando `CREATE TABLE`.  
D) funções de janela colapsam as linhas de cada grupo em uma única linha de saída, exatamente como `GROUP BY`.  
E) CTEs melhoram a legibilidade e modularização de consultas complexas (além de suportarem recursão via `WITH RECURSIVE` para hierarquias/grafos), enquanto funções de janela calculam agregações, rankings ou defasagens (`LAG`/`LEAD`) mantendo intacta a granularidade original das linhas.
---

### Questão 08 (Arquiteturas de Dados — Data Lake, Lakehouse e Data Mesh)
Uma autarquia federal deseja permitir que diferentes diretorias publiquem conjuntos de dados curados com contratos de esquema, SLAs de atualização e metadados claros para consumo por outras áreas, mantendo padrões unificados de segurança e privacidade automatizados.

Esse modelo organizacional e arquitetural corresponde ao paradigma de:

A) Replicação síncrona ponto a ponto sem catálogo de dados.  
B) Data Mart departamental isolado sem governança.  
C) Data Mesh, centrado em propriedade por domínio, dados como produto, plataforma *self-serve* e governança computacional federada.  
D) Banco transacional monolítico em 1FN.  
E) Armazenamento em fita magnética *cold storage*.
---

### Questão 09 (Metadados, Catálogo, Linhagem e Dados Mestres)
Na gestão arquitetural de dados corporativos, a distinção correta entre **metadados de negócio**, **metadados técnicos** e **linhagem de dados (*data lineage*)** é:

A) metadados de negócio descrevem conceitos, definições de indicadores, proprietários e termos do glossário; metadados técnicos descrevem esquemas, tipos de dados, formatos e conexões; e a linhagem rastreia a origem, transformações e destino dos dados ao longo de todo o ciclo de vida.  
B) dados mestres (*master data*) são exclusivamente logs efêmeros de transações em tempo real.  
C) catálogo de dados dispensa dicionário e glossário quando o banco é relacional.  
D) metadados técnicos definem regras de negócio e glossário corporativo; metadados de negócio descrevem tipos de colunas e índices físicos.  
E) linhagem de dados é sinônimo de backup incremental diário.
---

### Questão 10 (Otimização de Consultas e Planos de Execução)
Ao inspecionar o plano de execução (`EXPLAIN ANALYZE`) de uma consulta lenta sobre a tabela `OPERACOES(dt_op, id_banco, valor)`, indexada por um índice B-Tree em `dt_op`, o DBA observou um *Full Table Scan* (varredura sequencial completa) para o filtro `WHERE YEAR(dt_op) = 2026`.

A causa mais provável de o otimizador não utilizar o índice em `dt_op` e a correção recomendada são:

A) deve-se substituir `WHERE` por `HAVING` para forçar o uso do índice.  
B) aplicar a função `YEAR()` diretamente sobre a coluna indexada impede o uso eficiente do índice (*non-SARGable*); a correção é reescrever o predicado como faixa sargável: `WHERE dt_op >= '2026-01-01' AND dt_op < '2027-01-01'`.  
C) o comando `EXPLAIN` desativa automaticamente todos os índices da tabela.  
D) índices B-Tree só funcionam em consultas com `SELECT *`.  
E) o índice B-Tree não suporta datas; deve-se converter `dt_op` para texto livre.
---

## Parte II — Questão Discursiva (Até 30 linhas | 20 pontos)

**Enunciado:**  
Um departamento do Banco Central consolidará dados de balancetes mensais, operações diárias de crédito e cadastro de instituições financeiras (cujos atributos, como segmento prudencial e controle acionário, mudam ao longo do tempo) em uma nova camada analítica.

Responda de forma objetiva e técnica:
1. **Modelagem dimensional e histórico (8 pontos):** estruture a tabela fato e as principais dimensões (esquema Estrela), justificando como tratar mudanças históricas no cadastro das instituições por meio de *Slowly Changing Dimensions* (SCD Tipo 2).
2. **Desempenho e otimização SQL (6 pontos):** indique três práticas concretas de modelagem física e escrita SQL (como particionamento, indexação, predicados *SARGable* e uso de CTEs/*window functions*) para consultas analíticas sobre centenas de milhões de linhas.
3. **Metadados e rastreabilidade (6 pontos):** explique como catálogo de dados, glossário de negócio e linhagem (*data lineage*) asseguram auditabilidade das informações produzidas para a diretoria.

---

## Parte III — Gabarito Comentado e Espelho da Discursiva

| Questão | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Resposta** | **B** | **D** | **E** | **C** | **D** | **A** | **E** | **C** | **A** | **B** |

- **01 — B:** Como a chave primária é simples (`id_contrato`), não há dependência parcial (2FN satisfeita); há dependência **transitiva** (`id_contrato → id_cliente → nome_cliente, uf_cliente`), violando a **3FN**.
- **02 — D:** Estrela = dimensões desnormalizadas e menos JOINs (melhor leitura OLAP); Floco de Neve = dimensões normalizadas, menos redundância e mais JOINs.
- **03 — E:** Surgimento de novas linhas que satisfazem o predicado `WHERE` entre duas leituras da mesma transação é **phantom read** (evitado no nível `SERIALIZABLE`).
- **04 — C:** Índices *Bitmap* brilham em colunas de baixa cardinalidade com filtros `AND/OR` em OLAP/DW, mas sofrem alto bloqueio em escrita concorrente OLTP.
- **05 — D:** `WHERE` filtra linhas antes da agregação (`status = 'APROVADA'`); `HAVING` filtra grupos após `GROUP BY` (`SUM(valor) > 1000000`).
- **06 — A:** Clássica pegadinha FGV de SQL! Filtrar coluna da tabela da direita no `WHERE` elimina os `NULL`s produzidos pelo `LEFT JOIN`, transformando-o em `INNER JOIN`.
- **07 — E:** CTEs modularizam/permitem recursão; *window functions* preservam a granularidade linha a linha. (`LAG` olha para trás; `LEAD` olha para frente).
- **08 — C:** Descrição exata dos 4 pilares do Data Mesh.
- **09 — A:** Distinção precisa entre metadados de negócio, técnicos e linhagem.
- **10 — B:** Funções sobre a coluna indexada (`YEAR(dt_op)`) impedem busca por índice (*index seek*); intervalos explícitos tornam o predicado *SARGable*.

### Espelho da Discursiva (20 pontos)
- **Item 1 (8 pts):** Definir grão da tabela fato (ex.: operação/balancete por instituição e data) e dimensões (`DIM_TEMPO`, `DIM_INSTITUICAO`, `DIM_PRODUTO`) em esquema Estrela (4 pts); detalhar SCD Tipo 2 com *surrogate key*, `dt_inicio`, `dt_fim` e flag `ativo` para preservar a foto histórica do segmento/controle acionário (4 pts).
- **Item 2 (6 pts):** Três práticas concretas: particionamento por data (pruning), índices adequados/formato colunar, predicados *SARGable* e uso de CTEs/*window functions* evitando subconsultas correlacionadas custosas (2 pts cada).
- **Item 3 (6 pts):** Papel do glossário/metadados de negócio (definição única de métricas), catálogo técnico (descoberta e esquema) e linhagem ponta a ponta (rastreabilidade da origem até o painel/relatório para fins de auditoria) (2 pts cada).
