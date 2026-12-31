# Resumo Estratégico 03 — Guia da Prova Discursiva Nota 20 (FGV)
**Concurso:** Auditor do Banco Central do Brasil (Edital nº 01/2026 — Perfil 3: Inteligência de Dados)  
**Regras do Edital (Item 11):** 2 questões discursivas | Máximo **30 linhas** cada | **20 pontos** cada (total 40 pts) | Mínimo eliminatório: **10 pontos em cada questão** | Conteúdo: **exclusivamente Conhecimentos Específicos**.

---

## 1. Estrutura Nota 20 em 30 Linhas (1 Parágrafo por Quesito)

- **Linhas 1–2 (Micro-abertura técnica — 1 frase):** Enquadramento direto no contexto de supervisão/regulação do BCB.
- **Linhas 3–11 (Quesito A — 8 a 9 linhas):** Responda o 1º comando com termos exatos do edital e justificativa técnica.
- **Linhas 12–20 (Quesito B — 8 a 9 linhas):** Responda o 2º comando com controles concretos, normas (LGPD, DAMA-DMBOK, ISO 27001/27002) ou métodos nomeados.
- **Linhas 21–29 (Quesito C — 8 a 9 linhas):** Responda o 3º comando fechando com governança, riscos residuais, comunicação executiva ou supervisão humana.
- **Linha 30 (Fecho sintético em 1 frase):** Síntese do valor público entregue.

---

## 2. Os 5 Esqueletos Mais Prováveis para o BCB 2026/2027

1. **Lakehouse + Data Mesh + Observabilidade (E1 + E3):** Delta/Iceberg (ACID, *time travel*, *schema enforcement*) + 4 pilares do Data Mesh + CDC/Kafka (*streaming*) + Airflow/Spark/Parquet (*batch*) + idempotência + AQE/*salting* + observabilidade/FinOps.
2. **LLMs, RAG, Agentes e LGPD (E6 + E7):** RAG com *chunking* normativo + busca híbrida (BM25+vetorial) + *reranking* → *grounding*; controles contra alucinação (*faithfulness*), *indirect prompt injection* (privilégio mínimo, segregação, *guardrails*) e vazamento (mascaramento/ambiente isolado); RBAC/ABAC no banco vetorial + *human-in-the-loop*.
3. **Modelo Desbalanceado + SHAP + MLOps (E6 + E2):** Crítica à acurácia → PR-AUC, F1, Recall, *threshold* por custo; *split* temporal + `Pipeline` contra *data leakage*; SHAP local/global + auditoria de vieses/*proxies*; MLflow (*tracking*, *Model Registry*), Docker/K8s, monitoramento de *data/concept drift*.
4. **Avaliação Causal + Sobrevivência + EVT (E4):** Viés de seleção → DiD (tendências paralelas) ou RDD (teste de McCrary); inadimplência com censura à direita → Kaplan-Meier + Cox (resíduos de Schoenfeld); risco de cauda → EVT (*POT* / Pareto Generalizada, trade-off do limiar $u$) + comunicação de ICs.
5. **Governança DAMA-DMBOK + LGPD + Segurança (E7 + E8):** *Data Owner*, *Data Steward*, Custodiante + dimensões da qualidade + linhagem; *Privacy by Design*, anonimização vs. pseudonimização, mascaramento em homologação; RBAC/ABAC, Zero Trust, ISO 27001/27002 e priorização multicritério.
