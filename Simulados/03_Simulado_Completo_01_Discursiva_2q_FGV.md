# Simulado Completo 01 — Prova Discursiva (Padrão FGV)
**Aplicação Recomendada:** Turno da Tarde do Simulado Completo 01 (Semana 8 — 21/02/2027)  
**Tempo Total:** **4h00** (16h00 às 20h00 em condição real) | **Valor:** 40 pontos (2 × 20 pontos)  
**Regra Eliminatória:** Mínimo de **10,00 pontos em CADA questão** | Máximo **30 linhas** por questão | Somente **Conhecimentos Específicos**

---

## QUESTÃO DISCURSIVA 01 (20 pontos | Até 30 linhas)

**Contexto (E1 + E3 + E7):**  
O Banco Central recebeu a atribuição de ampliar o monitoramento diário de transações em arranjos de pagamentos instantâneos e operações de crédito de 1.400 instituições financeiras. Atualmente, os dados chegam por múltiplos canais: arquivos CSV pesados enviados em lote durante a madrugada e eventos contínuos provenientes de sistemas transacionais críticos. A arquitetura vigente duplica os dados entre um armazenamento bruto desorganizado (*Data Swamp*) e um Data Warehouse relacional que apresenta lentidão severa nas junções e já registrou exposição indevida de dados pessoais identificáveis em ambiente de homologação utilizado por cientistas de dados.

Na condição de Auditor do Banco Central (Área Inteligência de Dados), redija um parecer técnico estruturado (até 30 linhas) respondendo objetivamente aos seguintes pontos:
1. **Arquitetura alvo e modelagem (7 pontos):** justifique a migração para uma arquitetura **Data Lakehouse** combinada à modelagem dimensional para histórico cadastral das instituições (esquema Estrela e *Slowly Changing Dimensions* — SCD Tipo 2).
2. **Engenharia de ingestão, processamento e resiliência (7 pontos):** especifique como integrar o fluxo contínuo e o processamento em lote utilizando **CDC**, **Apache Kafka**, **Apache Spark** (incluindo formato **Parquet** e mitigação de *data skew*) e **Apache Airflow** com garantia de **idempotência** e observabilidade.
3. **Privacidade e governança em dados e homologação (6 pontos):** defina ações práticas baseadas na **LGPD** (*Privacy by Design*, minimização e distinção entre anonimização, pseudonimização e mascaramento em homologação) e papéis de governança (**DAMA-DMBOK**) com controle de acesso.

---

## QUESTÃO DISCURSIVA 02 (20 pontos | Até 30 linhas)

**Contexto (E4 + E6 + E8):**  
Para priorizar inspeções presenciais em instituições com risco de liquidez e fraude operacional, uma diretoria do BCB desenvolveu duas frentes analíticas:
- **Frente A:** Um modelo preditivo baseado em **LightGBM** treinado em uma base histórica altamente desbalanceada (0,8% de ocorrências críticas). A equipe celebrou uma acurácia de 99,2% obtida por validação cruzada aleatória (`KFold`), mas não avaliou interpretabilidade nem rotinas de monitoramento após implantação.
- **Frente B:** Um estudo para estimar se uma nova regra de divulgação obrigatória de risco aplicada apenas às instituições do segmento S1 causou redução efetiva na taxa de reclamações em comparação às instituições do segmento S2, acompanhando também o tempo até eventuais desenquadramentos regulatórios.

Na condição de Auditor do Banco Central (Área Inteligência de Dados), redija uma nota técnica (até 30 linhas) respondendo objetivamente aos seguintes pontos:
1. **Diagnóstico e correção da Frente A — ML e MLOps (8 pontos):** aponte as duas falhas metodológicas cometidas (acurácia sob desbalanceamento e validação aleatória em dados temporais/*data leakage*), indique métricas e controles corretos (incluindo **SHAP**) e estruture o ciclo de **MLOps** para monitorar *data drift* e *concept drift*.
2. **Desenho causal e temporal da Frente B (7 pontos):** explique por que uma comparação simples pós-regra é viesada e proponha a estratégia adequada combinando **Diferenças-em-Diferenças (DiD)** (com sua hipótese de identificação) e **Análise de Sobrevivência (Kaplan-Meier e Cox)** para eventos censurados à direita.
3. **Decisão institucional e comunicação de incertezas (5 pontos):** explique como integrar os resultados ao processo decisório de supervisão (*accountability*, uso de evidências, limites da automação/supervisão humana e comunicação de incertezas à diretoria).

---

## ESPELHO OFICIAL DE CORREÇÃO E RESPOSTAS-MODELO (30 LINHAS)

### Espelho — Questão Discursiva 01 (20 pontos)
- **Quesito 1 (7,0 pts):**
  - Justificativa do **Data Lakehouse** (ACID, *time travel*, *schema enforcement* sobre armazenamento aberto eliminando *Data Swamp* e duplicação DW/Lake): **3,5 pts**.
  - Modelagem dimensional em **Esquema Estrela** (fato granular + dimensões) + **SCD Tipo 2** (chave substituta, `dt_inicio`, `dt_fim`, indicador ativo) para preservar histórico das instituições: **3,5 pts**.
- **Quesito 2 (7,0 pts):**
  - Fluxo streaming (**CDC** via log de transações sem onerar origem + **Kafka** com particionamento por chave e *consumer groups*) + fluxo batch (**Airflow** apenas orquestrando DAGs acíclicas + **Spark** gravando em **Parquet** colunar): **3,5 pts**.
  - Otimização Spark contra *data skew* (AQE, *salting*, *broadcast join*), **idempotência** (sobrescrita atômica de partição / `MERGE` em *retries*) e observabilidade (*freshness*, volume, esquema, reconciliação): **3,5 pts**.
- **Quesito 3 (6,0 pts):**
  - **LGPD:** *Privacy by Design*, minimização, diferença entre **anonimização** (irreversível, fora da LGPD) vs. **pseudonimização** (reversível, dentro da LGPD) → aplicar **mascaramento/dados sintéticos** em homologação: **3,5 pts**.
  - **DAMA-DMBOK e Acesso:** papéis (*Data Owner*, *Data Steward*, *Data Custodian*), catálogo/linhagem e **RBAC/ABAC** sob privilégio mínimo e Zero Trust: **2,5 pts**.

#### Redação-Modelo — Questão 01 (referência 20/20):
```text
01  A superação do Data Swamp e da duplicação entre repositório bruto e Data Warehouse requer uma
02  arquitetura Data Lakehouse apoiada em formatos abertos transacionais (Delta Lake ou Iceberg). O
03  Lakehouse provê transações ACID, time travel e schema enforcement diretamente sobre objetos em
04  nuvem, unificando cargas de BI e Ciência de Dados sem silos. Para análises históricas de crédito
05  e pagamentos, a camada analítica deve adotar modelagem dimensional em esquema Estrela, utilizando
06  Slowly Changing Dimensions (SCD) Tipo 2 na dimensão de instituições financeiras — com chaves
07  substitutas e datas de vigência — para preservar fielmente mudanças cadastrais ao longo do tempo.
08  Na integração híbrida, alterações de bancos transacionais devem ser capturadas via Change Data
09  Capture (CDC) baseado em leitura assíncrona de logs (WAL/binlog), publicando eventos no Apache
10  Kafka com chave de particionamento para ordenação local e consumer groups independentes. Para
11  cargas em lote, o Apache Airflow atua estritamente como orquestrador de DAGs acíclicas, acionando
12  processamento distribuído no Apache Spark sobre arquivos Apache Parquet (formato colunar com
13  compressão e predicate pushdown). Gargalos de junção por data skew são mitigados via Adaptive
14  Query Execution (AQE), broadcast joins e salting. A resiliência é garantida pela idempotência
15  — reescrevendo partições de forma atômica ou via MERGE em retries — aliada à observabilidade de
16  freshness, volume, esquema e reconciliação numérica frente às fontes originais.
17  Por fim, sob a LGPD (Lei nº 13.709/2018), impõem-se Privacy by Design e minimização desde a
18  ingestão. Como a pseudonimização mantém vinculação reversível por chave separada e continua sob
19  a lei (art. 13, § 4º), o ambiente de homologação não deve receber dados produtivos expostos, mas
20  sim dados irreversivelmente anonimizados, mascarados ou sintéticos. Complementarmente, aplicam-se
21  os papéis do DAMA-DMBOK (Data Owner decisor, Data Steward curador de qualidade/linhagem e Data
22  Custodian técnico) combinados a controle de acesso RBAC/ABAC, privilégio mínimo e Zero Trust.
```

---

### Espelho — Questão Discursiva 02 (20 pontos)
- **Quesito 1 (8,0 pts):**
  - Crítica à acurácia sob 0,8% + indicação de **PR-AUC, Precisão, Recall, F1** e calibração de *threshold* por custo: **2,5 pts**.
  - Crítica ao `KFold` aleatório (*data leakage* temporal) → **split temporal (*out-of-time*)** + `Pipeline` ajustado só no treino: **2,0 pts**.
  - Explicabilidade local e global com **SHAP** + **MLOps** (MLflow *tracking/registry* + monitoramento de **data drift** $P(X)$ e **concept drift** $P(Y\mid X)$): **3,5 pts**.
- **Quesito 2 (7,0 pts):**
  - Viés de seleção na comparação simples (bancos S1 diferem estruturalmente dos S2 em porte e exposição): **2,0 pts**.
  - **DiD** comparando evolução antes/depois entre S1 e S2 sob hipótese de **tendências paralelas** (verificada por pré-tendências/*event study*): **2,5 pts**.
  - **Sobrevivência:** **Kaplan-Meier** (lida com **censura à direita** sem descartar adimplentes) + **modelo de Cox** (*hazard ratios* validando riscos proporcionais via resíduos de Schoenfeld): **2,5 pts**.
- **Quesito 3 (5,0 pts):**
  - **Accountability** e supervisão humana (*human-in-the-loop*): modelos e escores priorizam inspeções sem substituir o devido processo administrativo/julgamento prudencial: **2,5 pts**.
  - Comunicação executiva de incertezas (intervalos de confiança, diferença entre correlação/SHAP e causalidade, limites de validade externa): **2,5 pts**.

#### Redação-Modelo — Questão 02 (referência 20/20):
```text
01  Na Frente A, a acurácia de 99,2% sob prevalência de 0,8% é ilusória, pois um classificador nulo
02  atingiria 99,2% sem identificar nenhuma fragilidade. Deve-se avaliar o LightGBM com PR-AUC,
03  Precisão, Revocação e F1-Score, calibrando o limiar pelo custo assimétrico de falsos negativos.
04  Adicionalmente, o KFold aleatório viola a ordem cronológica e introduz data leakage ao usar
05  padrões futuros no treino; impõe-se validação temporal (out-of-time) com transformações
06  encapsuladas em Pipeline. Para transparência aos inspetores, aplicam-se valores SHAP (explicação
07  aditiva local por alerta e global, sem confundir associação com causalidade). Em produção, o
08  ciclo MLOps via MLflow deve versionar experimentos e artefatos no Model Registry e monitorar
09  continuamente data drift nas entradas (PSI/KS) e concept drift na queda de desempenho após
10  confirmação dos rótulos, acionando retreinamento controlado e fallback.
11  Na Frente B, comparar apenas médias pós-regra entre S1 e S2 gera viés de seleção, pois bancos S1
12  possuem porte e complexidade distintos. Recomenda-se o estimador de Diferenças-em-Diferenças
13  (DiD) sobre painel pré e pós-norma, sustentado pela hipótese de tendências paralelas — testável
14  por event study no período pré-regra e placebos — com erros-padrão clusterizados por instituição.
15  Para modelar o tempo até desenquadramentos com contratos ou instituições ainda regulares ao fim
16  do estudo (censura à direita), utiliza-se Análise de Sobrevivência: Kaplan-Meier estima curvas S(t)
17  sem descartar censurados, e o modelo semiparamétrico de Cox estima hazard ratios ajustadas,
18  validando o pressuposto de riscos proporcionais mediante os resíduos de Schoenfeld.
19  Por fim, no processo decisório institucional, modelos analíticos devem atuar como apoio à
20  priorização baseada em risco, preservando supervisão humana (human-in-the-loop) e accountability
21  para assegurar o devido processo legal antes de medidas sancionadoras. A comunicação executiva à
22  diretoria deve apresentar intervalos de confiança, distinguir predição de impacto causal e
23  explicitar premissas e limites de validade externa das estimativas.
```
