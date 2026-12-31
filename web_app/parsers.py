"""Parsers and data loaders for the BCB 2026 study workspace."""
from __future__ import annotations

import glob
import os
import re
from pathlib import Path
from typing import Any

from markdown_it import MarkdownIt

BASE_DIR = Path(__file__).resolve().parent.parent

MD = MarkdownIt("commonmark", {"html": False, "breaks": False, "linkify": False}).enable("table")

DISCIPLINES_META = [
    {"code": "G1", "module": "Gerais", "name": "Língua Portuguesa", "short": "Português FGV", "q_exam": 10, "tier": "Tier S",
     "guide_doc": "Guias_Teoricos/01_Modulo_I_Conhecimentos_Gerais_FGV.md",
     "summary_docs": ["Guia_Cadernos_Questoes_FGV_BCB_2026.md", "Resumos_Estrategicos/05_Dossie_Inteligencia_Provas_FGV_2024_2026.md"],
     "anki_tags": ["BCB_G1_Portugues"],
     "notebooks": ["01_BCB_Portugues_FGV_AltoNivel.md"],
     "videos": ["Videoaulas/01_Conhecimentos_Gerais/Aula_04_Portugues_FGV_Alto_Nivel.mp4"],
     "podcasts": ["Podcasts/01_Conhecimentos_Gerais/EP01_Portugues_Ingles_e_RLM_FGV.mp3", "Podcasts/05_BI_Decisao_e_Discursiva/EP09_RaioX_Provas_FGV_2024_2026_e_Armadilhas_Ocultas.mp3"]},
    {"code": "G2", "module": "Gerais", "name": "Língua Inglesa", "short": "Inglês", "q_exam": 8, "tier": "Tier A",
     "guide_doc": "Guias_Teoricos/01_Modulo_I_Conhecimentos_Gerais_FGV.md",
     "summary_docs": ["Guia_Cadernos_Questoes_FGV_BCB_2026.md"],
     "anki_tags": ["BCB_G2_Ingles"],
     "notebooks": ["02_BCB_Ingles_FGV_EconomiaTI.md"],
     "videos": ["Videoaulas/01_Conhecimentos_Gerais/Aula_05_Ingles_Tecnico_Financeiro_Dados.mp4"],
     "podcasts": ["Podcasts/01_Conhecimentos_Gerais/EP01_Portugues_Ingles_e_RLM_FGV.mp3"]},
    {"code": "G3", "module": "Gerais", "name": "Raciocínio Lógico Matemático", "short": "RLM", "q_exam": 6, "tier": "Tier B",
     "guide_doc": "Guias_Teoricos/01_Modulo_I_Conhecimentos_Gerais_FGV.md",
     "summary_docs": ["Guia_Cadernos_Questoes_FGV_BCB_2026.md"],
     "anki_tags": ["BCB_G3_RLM"],
     "notebooks": ["03_BCB_RLM_FGV_Exatas.md"],
     "videos": ["Videoaulas/01_Conhecimentos_Gerais/Aula_06_Raciocinio_Logico_Matematico_FGV.mp4"],
     "podcasts": ["Podcasts/01_Conhecimentos_Gerais/EP01_Portugues_Ingles_e_RLM_FGV.mp3"]},
    {"code": "G4", "module": "Gerais", "name": "Legislação e Ética", "short": "Legislação & Ética", "q_exam": 6, "tier": "Tier B",
     "guide_doc": "Guias_Teoricos/01_Modulo_I_Conhecimentos_Gerais_FGV.md",
     "summary_docs": ["Resumos_Estrategicos/02_Vade_Mecum_Enxuto_Legislacao_LGPD.md", "Resumos_Estrategicos/05_Dossie_Inteligencia_Provas_FGV_2024_2026.md"],
     "anki_tags": ["BCB_G4_Legislacao"],
     "notebooks": ["04_BCB_Legislacao_Etica_FGV.md"],
     "videos": ["Videoaulas/01_Conhecimentos_Gerais/Aula_07_Legislacao_Etica_Governanca_Publica.mp4", "Videoaulas/01_Conhecimentos_Gerais/Aprof_01_Lei_8112_e_Lei_12846_Anticorrupcao_FGV.mp4"],
     "podcasts": ["Podcasts/01_Conhecimentos_Gerais/EP02_Legislacao_Etica_8112_8429_12846_LC179.mp3"]},
    {"code": "E1", "module": "Específicos", "name": "1. Fundamentos, Arquitetura, Modelagem e Bancos de Dados", "short": "E1 • Arquitetura, BD e SQL", "q_exam": 10, "tier": "Tier S",
     "guide_doc": "Guias_Teoricos/02_E1_Arquitetura_Modelagem_SQL_NoSQL.md",
     "summary_docs": ["Resumos_Estrategicos/04_Guia_Bolso_SQL_DAX_Python_R.md", "Discursiva/01_Banco_Temas_e_Modelos_Nota_20.md"],
     "anki_tags": ["BCB_E1_Arquitetura", "BCB_E1_SQL"],
     "notebooks": ["05_BCB_E1_Arquitetura_BD_SQL.md", "02_Caderno_FGV_DataMesh_Lakehouse_Engenharia_Dados.md", "04_Caderno_FGV_Defaults_Python_R_e_Espelho_CVM_ALEGO_DATAPREV.md"],
     "videos": ["Videoaulas/02_Arquitetura_Engenharia_e_Programacao/Aula_01_Arquitetura_Lakehouse_DataMesh_SQL.mp4", "Videoaulas/02_Arquitetura_Engenharia_e_Programacao/Aprof_02_SQL_Avancado_Window_Functions_e_Tuning_FGV.mp4"],
     "podcasts": ["Podcasts/02_Arquitetura_Engenharia_e_Programacao/EP03_Arquitetura_Lakehouse_DataMesh_e_SQL_FGV.mp3"]},
    {"code": "E2", "module": "Específicos", "name": "2. Programação e Engenharia de Software Aplicada a Dados", "short": "E2 • Python, R & Eng. SW", "q_exam": 6, "tier": "Tier A",
     "guide_doc": "Guias_Teoricos/03_E2_Programacao_Python_R_EngSoftware.md",
     "summary_docs": ["Resumos_Estrategicos/04_Guia_Bolso_SQL_DAX_Python_R.md", "Resumos_Estrategicos/05_Dossie_Inteligencia_Provas_FGV_2024_2026.md"],
     "anki_tags": ["BCB_E2_PythonR", "BCB_E2_EngSoftware"],
     "notebooks": ["06_BCB_E2_Python_R_EngSoftware.md", "04_Caderno_FGV_Defaults_Python_R_e_Espelho_CVM_ALEGO_DATAPREV.md"],
     "videos": ["Videoaulas/02_Arquitetura_Engenharia_e_Programacao/Aula_08_Programacao_Python_R_EngSoftware.mp4", "Videoaulas/06_Discursiva_e_Estrategia_de_Prova/Especial_RaioX_Provas_FGV_2024_2026_e_Defaults_Python_R.mp4"],
     "podcasts": ["Podcasts/02_Arquitetura_Engenharia_e_Programacao/EP04_BigData_Kafka_Spark_Python_e_R.mp3", "Podcasts/05_BI_Decisao_e_Discursiva/EP09_RaioX_Provas_FGV_2024_2026_e_Armadilhas_Ocultas.mp3"]},
    {"code": "E3", "module": "Específicos", "name": "3. Engenharia, Integração e Processamento de Dados", "short": "E3 • Big Data, Kafka & Spark", "q_exam": 8, "tier": "Tier S",
     "guide_doc": "Guias_Teoricos/04_E3_Engenharia_Integracao_BigData_Cloud.md",
     "summary_docs": ["Discursiva/01_Banco_Temas_e_Modelos_Nota_20.md"],
     "anki_tags": ["BCB_E3_EngDados"],
     "notebooks": ["07_BCB_E3_Engenharia_BigData.md", "02_Caderno_FGV_DataMesh_Lakehouse_Engenharia_Dados.md", "04_Caderno_FGV_Defaults_Python_R_e_Espelho_CVM_ALEGO_DATAPREV.md"],
     "videos": ["Videoaulas/02_Arquitetura_Engenharia_e_Programacao/Aula_01_Arquitetura_Lakehouse_DataMesh_SQL.mp4", "Videoaulas/02_Arquitetura_Engenharia_e_Programacao/Aprof_03_Apache_Kafka_e_Spark_Arquitetura_Distribuida_FGV.mp4"],
     "podcasts": ["Podcasts/02_Arquitetura_Engenharia_e_Programacao/EP04_BigData_Kafka_Spark_Python_e_R.mp3", "Podcasts/02_Arquitetura_Engenharia_e_Programacao/EP03_Arquitetura_Lakehouse_DataMesh_e_SQL_FGV.mp3"]},
    {"code": "E4", "module": "Específicos", "name": "4. Probabilidade, Estatística, Econometria e Inferência", "short": "E4 • Estatística & Causalidade", "q_exam": 10, "tier": "Tier S",
     "guide_doc": "Guias_Teoricos/05_E4_Estatistica_Econometria_Causalidade_EVT.md",
     "summary_docs": ["Resumos_Estrategicos/01_Formulario_Estatistica_Econometria_ML.md", "Resumos_Estrategicos/04_Guia_Bolso_SQL_DAX_Python_R.md"],
     "anki_tags": ["BCB_E4_Estatistica"],
     "notebooks": ["08_BCB_E4_Estatistica_Econometria.md", "03_Caderno_FGV_Inferencia_Causal_Sobrevivencia_Valores_Extremos.md", "04_Caderno_FGV_Defaults_Python_R_e_Espelho_CVM_ALEGO_DATAPREV.md"],
     "videos": ["Videoaulas/03_Estatistica_Econometria_e_Causalidade/Aula_02_Inferencia_Causal_Sobrevivencia_ValoresExtremos.mp4", "Videoaulas/03_Estatistica_Econometria_e_Causalidade/Aprof_04_Inferencia_Causal_DiD_RDD_Sintetico_e_PSM_FGV.mp4"],
     "podcasts": ["Podcasts/03_Estatistica_Econometria_e_Causalidade/EP05_Estatistica_Causalidade_Sobrevivencia_e_ValoresExtremos.mp3"]},
    {"code": "E5", "module": "Específicos", "name": "5. Análise, Inteligência de Negócios e Visualização de Dados", "short": "E5 • BI, Power BI & DAX", "q_exam": 6, "tier": "Tier B",
     "guide_doc": "Guias_Teoricos/06_E5_Analise_BI_PowerBI_DAX_Visualizacao.md",
     "summary_docs": ["Resumos_Estrategicos/04_Guia_Bolso_SQL_DAX_Python_R.md", "Resumos_Estrategicos/05_Dossie_Inteligencia_Provas_FGV_2024_2026.md"],
     "anki_tags": ["BCB_E5_BI"],
     "notebooks": ["09_BCB_E5_BI_PowerBI_Visualizacao.md", "04_Caderno_FGV_Defaults_Python_R_e_Espelho_CVM_ALEGO_DATAPREV.md"],
     "videos": ["Videoaulas/05_BI_Visualizacao_e_Decisao_Publica/Aula_09_BI_PowerBI_DAX_Visualizacao.mp4"],
     "podcasts": ["Podcasts/05_BI_Decisao_e_Discursiva/EP08_PowerBI_DAX_Decisao_Publica_e_Discursiva_Nota_20.mp3"]},
    {"code": "E6", "module": "Específicos", "name": "6. Aprendizado de Máquina, Ciência de Dados e IA", "short": "E6 • ML, Deep Learning & GenAI", "q_exam": 8, "tier": "Tier S",
     "guide_doc": "Guias_Teoricos/07_E6_ML_DeepLearning_NLP_GenAI_MLOps.md",
     "summary_docs": ["Resumos_Estrategicos/01_Formulario_Estatistica_Econometria_ML.md", "Resumos_Estrategicos/05_Dossie_Inteligencia_Provas_FGV_2024_2026.md"],
     "anki_tags": ["BCB_E6_ML_IA"],
     "notebooks": ["10_BCB_E6_ML_DeepLearning_GenAI.md", "01_Caderno_FGV_LLMs_RAG_Agentes_IA_Responsavel.md", "04_Caderno_FGV_Defaults_Python_R_e_Espelho_CVM_ALEGO_DATAPREV.md"],
     "videos": ["Videoaulas/04_IA_Machine_Learning_e_Governanca/Aula_03_LLMs_RAG_Agentes_MLOps_LGPD.mp4", "Videoaulas/04_IA_Machine_Learning_e_Governanca/Aprof_05_LLMs_RAG_Hibrido_Agentes_e_Guardrails_FGV.mp4", "Videoaulas/06_Discursiva_e_Estrategia_de_Prova/Especial_RaioX_Provas_FGV_2024_2026_e_Defaults_Python_R.mp4"],
     "podcasts": ["Podcasts/04_IA_Machine_Learning_e_Governanca/EP06_ML_LLMs_RAG_Agentes_e_MLOps.mp3", "Podcasts/05_BI_Decisao_e_Discursiva/EP09_RaioX_Provas_FGV_2024_2026_e_Armadilhas_Ocultas.mp3"]},
    {"code": "E7", "module": "Específicos", "name": "7. Qualidade, Governança, Privacidade, Segurança, Ética e IA Responsável", "short": "E7 • Governança, LGPD & Segurança", "q_exam": 6, "tier": "Tier A",
     "guide_doc": "Guias_Teoricos/08_E7_Qualidade_Governanca_LGPD_Seguranca_IAResp.md",
     "summary_docs": ["Resumos_Estrategicos/02_Vade_Mecum_Enxuto_Legislacao_LGPD.md", "Resumos_Estrategicos/05_Dossie_Inteligencia_Provas_FGV_2024_2026.md"],
     "anki_tags": ["BCB_E7_Governanca"],
     "notebooks": ["11_BCB_E7_Governanca_LGPD_Seguranca.md", "01_Caderno_FGV_LLMs_RAG_Agentes_IA_Responsavel.md", "04_Caderno_FGV_Defaults_Python_R_e_Espelho_CVM_ALEGO_DATAPREV.md"],
     "videos": ["Videoaulas/04_IA_Machine_Learning_e_Governanca/Aula_03_LLMs_RAG_Agentes_MLOps_LGPD.mp4", "Videoaulas/04_IA_Machine_Learning_e_Governanca/Aprof_05_LLMs_RAG_Hibrido_Agentes_e_Guardrails_FGV.mp4"],
     "podcasts": ["Podcasts/04_IA_Machine_Learning_e_Governanca/EP07_Governanca_DAMA_LGPD_Seguranca_e_IAResponsavel.mp3", "Podcasts/05_BI_Decisao_e_Discursiva/EP09_RaioX_Provas_FGV_2024_2026_e_Armadilhas_Ocultas.mp3"]},
    {"code": "E8", "module": "Específicos", "name": "8. Inteligência de Decisão, Setor Público e Contexto Institucional", "short": "E8 • Decisão, Setor Público & SupTech", "q_exam": 6, "tier": "Tier B",
     "guide_doc": "Guias_Teoricos/09_E8_Decisao_SetorPublico_Gestao_SupTech.md",
     "summary_docs": ["Resumos_Estrategicos/03_Guia_Discursiva_Nota_20_FGV.md"],
     "anki_tags": ["BCB_E8_Decisao"],
     "notebooks": ["12_BCB_E8_Decisao_SetorPublico.md"],
     "videos": ["Videoaulas/05_BI_Visualizacao_e_Decisao_Publica/Aula_10_Inteligencia_Decisao_Setor_Publico.mp4"],
     "podcasts": ["Podcasts/05_BI_Decisao_e_Discursiva/EP08_PowerBI_DAX_Decisao_Publica_e_Discursiva_Nota_20.mp3"]},
]

VIDEOAULAS_CATALOG = [
    {"num": 1, "code": "A01", "axis": "02. Arquitetura, Engenharia & Programação", "title": "Aula 01 — Arquitetura, Lakehouse, Data Mesh, SQL & Big Data", "disc": "E1 + E3 (18q)", "path": "Videoaulas/02_Arquitetura_Engenharia_e_Programacao/Aula_01_Arquitetura_Lakehouse_DataMesh_SQL.mp4"},
    {"num": 2, "code": "A02", "axis": "03. Estatística, Econometria & Causalidade", "title": "Aula 02 — Inferência Causal, Sobrevivência & Valores Extremos", "disc": "E4 (10q)", "path": "Videoaulas/03_Estatistica_Econometria_e_Causalidade/Aula_02_Inferencia_Causal_Sobrevivencia_ValoresExtremos.mp4"},
    {"num": 3, "code": "A03", "axis": "04. IA, Machine Learning & Governança", "title": "Aula 03 — LLMs, RAG, Agentes, MLOps & LGPD", "disc": "E6 + E7 (14q)", "path": "Videoaulas/04_IA_Machine_Learning_e_Governanca/Aula_03_LLMs_RAG_Agentes_MLOps_LGPD.mp4"},
    {"num": 4, "code": "A04", "axis": "01. Conhecimentos Gerais", "title": "Aula 04 — Língua Portuguesa FGV de Alto Nível", "disc": "Português (10q)", "path": "Videoaulas/01_Conhecimentos_Gerais/Aula_04_Portugues_FGV_Alto_Nivel.mp4"},
    {"num": 5, "code": "A05", "axis": "01. Conhecimentos Gerais", "title": "Aula 05 — Inglês Técnico Financeiro e de Dados", "disc": "Inglês (8q)", "path": "Videoaulas/01_Conhecimentos_Gerais/Aula_05_Ingles_Tecnico_Financeiro_Dados.mp4"},
    {"num": 6, "code": "A06", "axis": "01. Conhecimentos Gerais", "title": "Aula 06 — Raciocínio Lógico-Matemático FGV", "disc": "RLM (6q)", "path": "Videoaulas/01_Conhecimentos_Gerais/Aula_06_Raciocinio_Logico_Matematico_FGV.mp4"},
    {"num": 7, "code": "A07", "axis": "01. Conhecimentos Gerais", "title": "Aula 07 — Legislação, Ética e Governança Pública", "disc": "Legislação (6q)", "path": "Videoaulas/01_Conhecimentos_Gerais/Aula_07_Legislacao_Etica_Governanca_Publica.mp4"},
    {"num": 8, "code": "A08", "axis": "02. Arquitetura, Engenharia & Programação", "title": "Aula 08 — Programação Python, R & Engenharia de Software", "disc": "E2 (6q)", "path": "Videoaulas/02_Arquitetura_Engenharia_e_Programacao/Aula_08_Programacao_Python_R_EngSoftware.mp4"},
    {"num": 9, "code": "A09", "axis": "05. BI, Visualização & Decisão Pública", "title": "Aula 09 — BI, Power BI, DAX & Visualização", "disc": "E5 (6q)", "path": "Videoaulas/05_BI_Visualizacao_e_Decisao_Publica/Aula_09_BI_PowerBI_DAX_Visualizacao.mp4"},
    {"num": 10, "code": "A10", "axis": "05. BI, Visualização & Decisão Pública", "title": "Aula 10 — Inteligência de Decisão & Setor Público", "disc": "E8 (6q)", "path": "Videoaulas/05_BI_Visualizacao_e_Decisao_Publica/Aula_10_Inteligencia_Decisao_Setor_Publico.mp4"},
    {"num": 11, "code": "A11", "axis": "06. Discursiva & Estratégia de Prova", "title": "Aula 11 — Oficina da Discursiva Nota 20 FGV", "disc": "Discursiva (40 pts)", "path": "Videoaulas/06_Discursiva_e_Estrategia_de_Prova/Aula_11_Oficina_Discursiva_Nota_20_FGV.mp4"},
    {"num": 12, "code": "A12", "axis": "06. Discursiva & Estratégia de Prova", "title": "Aula 12 — Revisão Final & Estratégia do Dia da Prova", "disc": "Semana 15 / Dia D", "path": "Videoaulas/06_Discursiva_e_Estrategia_de_Prova/Aula_12_Revisao_Final_Estrategia_Prova_BCB.mp4"},
    {"num": 13, "code": "P01", "axis": "01. Conhecimentos Gerais (Aprofundamentos)", "title": "Aprof. 01 — Lei 8.112/90 & Lei 12.846/13 Anticorrupção (FGV)", "disc": "G4 (6q) • ~5m", "path": "Videoaulas/01_Conhecimentos_Gerais/Aprof_01_Lei_8112_e_Lei_12846_Anticorrupcao_FGV.mp4"},
    {"num": 14, "code": "P02", "axis": "02. Arquitetura, Engenharia & Programação (Aprofundamentos)", "title": "Aprof. 02 — SQL Avançado, Window Functions & Tuning FGV", "disc": "E1 (10q) • ~5m", "path": "Videoaulas/02_Arquitetura_Engenharia_e_Programacao/Aprof_02_SQL_Avancado_Window_Functions_e_Tuning_FGV.mp4"},
    {"num": 15, "code": "P03", "axis": "02. Arquitetura, Engenharia & Programação (Aprofundamentos)", "title": "Aprof. 03 — Apache Kafka & Spark: Arquitetura Distribuída FGV", "disc": "E3 (8q) • ~5m", "path": "Videoaulas/02_Arquitetura_Engenharia_e_Programacao/Aprof_03_Apache_Kafka_e_Spark_Arquitetura_Distribuida_FGV.mp4"},
    {"num": 16, "code": "P04", "axis": "03. Estatística, Econometria & Causalidade (Aprofundamentos)", "title": "Aprof. 04 — Inferência Causal: DiD, RDD, Controle Sintético & PSM", "disc": "E4 (10q) • ~5m", "path": "Videoaulas/03_Estatistica_Econometria_e_Causalidade/Aprof_04_Inferencia_Causal_DiD_RDD_Sintetico_e_PSM_FGV.mp4"},
    {"num": 17, "code": "P05", "axis": "04. IA, Machine Learning & Governança (Aprofundamentos)", "title": "Aprof. 05 — LLMs, RAG Híbrido, Agentes & Guardrails FGV", "disc": "E6 + E7 (14q) • ~5m", "path": "Videoaulas/04_IA_Machine_Learning_e_Governanca/Aprof_05_LLMs_RAG_Hibrido_Agentes_e_Guardrails_FGV.mp4"},
    {"num": 18, "code": "ESP01", "axis": "06. Discursiva & Estratégia de Prova", "title": "Especial — Raio-X Provas FGV 2024–2026 & Defaults Python/R", "disc": "E2 + E6 + FGV 2026", "path": "Videoaulas/06_Discursiva_e_Estrategia_de_Prova/Especial_RaioX_Provas_FGV_2024_2026_e_Defaults_Python_R.mp4"},
]

PODCASTS_CATALOG = [
    {"num": 1, "code": "EP01", "axis": "01. Conhecimentos Gerais", "title": "EP 01 — Português, Inglês Técnico e RLM (FGV)", "disc": "G1 + G2 + G3 (24q)", "duration": "~3m10s", "path": "Podcasts/01_Conhecimentos_Gerais/EP01_Portugues_Ingles_e_RLM_FGV.mp3"},
    {"num": 2, "code": "EP02", "axis": "01. Conhecimentos Gerais", "title": "EP 02 — Legislação, Ética, Leis 8.112, 8.429, 12.846 & LC 179", "disc": "G4 (6q)", "duration": "~3m16s", "path": "Podcasts/01_Conhecimentos_Gerais/EP02_Legislacao_Etica_8112_8429_12846_LC179.mp3"},
    {"num": 3, "code": "EP03", "axis": "02. Arquitetura, Engenharia & Programação", "title": "EP 03 — Arquitetura, Lakehouse, Data Mesh & SQL FGV", "disc": "E1 (10q)", "duration": "~3m34s", "path": "Podcasts/02_Arquitetura_Engenharia_e_Programacao/EP03_Arquitetura_Lakehouse_DataMesh_e_SQL_FGV.mp3"},
    {"num": 4, "code": "EP04", "axis": "02. Arquitetura, Engenharia & Programação", "title": "EP 04 — Big Data, Kafka, Spark, Python & R", "disc": "E2 + E3 (14q)", "duration": "~3m26s", "path": "Podcasts/02_Arquitetura_Engenharia_e_Programacao/EP04_BigData_Kafka_Spark_Python_e_R.mp3"},
    {"num": 5, "code": "EP05", "axis": "03. Estatística, Econometria & Causalidade", "title": "EP 05 — Estatística, Causalidade, Sobrevivência & Valores Extremos", "disc": "E4 (10q)", "duration": "~3m36s", "path": "Podcasts/03_Estatistica_Econometria_e_Causalidade/EP05_Estatistica_Causalidade_Sobrevivencia_e_ValoresExtremos.mp3"},
    {"num": 6, "code": "EP06", "axis": "04. IA, Machine Learning & Governança", "title": "EP 06 — Machine Learning, LLMs, RAG, Agentes & MLOps", "disc": "E6 (8q)", "duration": "~3m49s", "path": "Podcasts/04_IA_Machine_Learning_e_Governanca/EP06_ML_LLMs_RAG_Agentes_e_MLOps.mp3"},
    {"num": 7, "code": "EP07", "axis": "04. IA, Machine Learning & Governança", "title": "EP 07 — Governança DAMA, LGPD, Segurança & IA Responsável", "disc": "E7 (6q)", "duration": "~4m05s", "path": "Podcasts/04_IA_Machine_Learning_e_Governanca/EP07_Governanca_DAMA_LGPD_Seguranca_e_IAResponsavel.mp3"},
    {"num": 8, "code": "EP08", "axis": "05. BI, Decisão & Discursiva", "title": "EP 08 — Power BI, DAX, Decisão Pública & Discursiva Nota 20", "disc": "E5 + E8 + Disc.", "duration": "~3m47s", "path": "Podcasts/05_BI_Decisao_e_Discursiva/EP08_PowerBI_DAX_Decisao_Publica_e_Discursiva_Nota_20.mp3"},
    {"num": 9, "code": "EP09", "axis": "05. BI, Decisão & Discursiva", "title": "EP 09 — Raio-X Provas FGV 2024–2026 & Armadilhas Ocultas", "disc": "CVM/ALEGO/DATAPREV", "duration": "~3m51s", "path": "Podcasts/05_BI_Decisao_e_Discursiva/EP09_RaioX_Provas_FGV_2024_2026_e_Armadilhas_Ocultas.mp3"},
]

EDITAL_TOPICS = [
    {"c": "G1.01", "m": "Gerais", "d": "Língua Portuguesa", "q": 10, "p": "Alta", "t": "Compreensão e interpretação de textos de gêneros variados; tipos e gêneros textuais"},
    {"c": "G1.02", "m": "Gerais", "d": "Língua Portuguesa", "q": 10, "p": "Alta", "t": "Domínio da ortografia oficial e significação das palavras (semântica)"},
    {"c": "G1.03", "m": "Gerais", "d": "Língua Portuguesa", "q": 10, "p": "Alta", "t": "Mecanismos de coesão textual: referenciação, substituição, repetição e conectores"},
    {"c": "G1.04", "m": "Gerais", "d": "Língua Portuguesa", "q": 10, "p": "Alta", "t": "Emprego de tempos e modos verbais e classes de palavras"},
    {"c": "G1.05", "m": "Gerais", "d": "Língua Portuguesa", "q": 10, "p": "Alta", "t": "Estrutura morfossintática: coordenação, subordinação e pontuação"},
    {"c": "G1.06", "m": "Gerais", "d": "Língua Portuguesa", "q": 10, "p": "Alta", "t": "Concordância verbal e nominal; regência verbal e nominal; crase; colocação pronominal"},
    {"c": "G1.07", "m": "Gerais", "d": "Língua Portuguesa", "q": 10, "p": "Alta", "t": "Reescrita de frases e parágrafos; reorganização sintática e níveis de formalidade"},
    {"c": "G2.01", "m": "Gerais", "d": "Língua Inglesa", "q": 8, "p": "Alta", "t": "Compreensão e interpretação de textos em língua inglesa (ideias principais e secundárias)"},
    {"c": "G2.02", "m": "Gerais", "d": "Língua Inglesa", "q": 8, "p": "Alta", "t": "Vocabulário técnico/econômico e estruturas gramaticais aplicadas ao sentido do texto"},
    {"c": "G2.03", "m": "Gerais", "d": "Língua Inglesa", "q": 8, "p": "Alta", "t": "Informações explícitas, implícitas, inferências e relação entre ideias/textos distintos"},
    {"c": "G3.01", "m": "Gerais", "d": "Raciocínio Lógico Matemático", "q": 6, "p": "Alta", "t": "Lógica proposicional: conectivos, equivalências, negações, quantificadores e predicados"},
    {"c": "G3.02", "m": "Gerais", "d": "Raciocínio Lógico Matemático", "q": 6, "p": "Alta", "t": "Conjuntos, operações, diagramas lógicos e estrutura lógica de relações arbitrárias"},
    {"c": "G3.03", "m": "Gerais", "d": "Raciocínio Lógico Matemático", "q": 6, "p": "Alta", "t": "Números reais, porcentagem, juros, proporcionalidade direta/inversa e medidas"},
    {"c": "G3.04", "m": "Gerais", "d": "Raciocínio Lógico Matemático", "q": 6, "p": "Alta", "t": "Problemas de contagem (análise combinatória) e noções de probabilidade"},
    {"c": "G3.05", "m": "Gerais", "d": "Raciocínio Lógico Matemático", "q": 6, "p": "Média", "t": "Análise de gráficos e tabelas; noções de estatística (média, moda, mediana, desvio padrão)"},
    {"c": "G3.06", "m": "Gerais", "d": "Raciocínio Lógico Matemático", "q": 6, "p": "Complementar", "t": "Geometria básica (ângulos, triângulos, polígonos, áreas), plano cartesiano e matrizes"},
    {"c": "G4.01", "m": "Gerais", "d": "Legislação e Ética", "q": 6, "p": "Alta", "t": "Princípios constitucionais da Adm. Pública, moralidade, probidade, integridade e conflito de interesses"},
    {"c": "G4.02", "m": "Gerais", "d": "Legislação e Ética", "q": 6, "p": "Alta", "t": "Lei nº 8.112/1990: deveres, vedações, responsabilização (adm., civil, penal), PAD e sanções"},
    {"c": "G4.03", "m": "Gerais", "d": "Legislação e Ética", "q": 6, "p": "Alta", "t": "Lei nº 8.429/1992 (Improbidade Administrativa pós-14.230/21): atos, dolo e prescrição"},
    {"c": "G4.04", "m": "Gerais", "d": "Legislação e Ética", "q": 6, "p": "Alta", "t": "Lei nº 12.846/2013 (Lei Anticorrupção): responsabilidade objetiva, atos lesivos, leniência e integridade"},
    {"c": "E1.01", "m": "Específicos", "d": "1. Fundamentos, Arquitetura, Modelagem e Bancos de Dados", "q": 10, "p": "Média", "t": "Dado, informação, conhecimento, evidência e inteligência; tipos de dados (estruturados, geoespaciais, mestres)"},
    {"c": "E1.02", "m": "Específicos", "d": "1. Fundamentos, Arquitetura, Modelagem e Bancos de Dados", "q": 10, "p": "Alta", "t": "Ciclo de vida dos dados, fontes internas/externas, dados abertos/restritos, metadados, catálogo e linhagem"},
    {"c": "E1.03", "m": "Específicos", "d": "1. Fundamentos, Arquitetura, Modelagem e Bancos de Dados", "q": 10, "p": "Alta", "t": "Arquiteturas de dados: Data Warehouse, Data Mart, Data Lake, Lakehouse, Data Mesh; OLTP vs OLAP; nuvem"},
    {"c": "E1.04", "m": "Específicos", "d": "1. Fundamentos, Arquitetura, Modelagem e Bancos de Dados", "q": 10, "p": "Alta", "t": "Modelagem conceitual, lógica e física (MER); integridade referencial, normalização e desnormalização"},
    {"c": "E1.05", "m": "Específicos", "d": "1. Fundamentos, Arquitetura, Modelagem e Bancos de Dados", "q": 10, "p": "Alta", "t": "Modelagem dimensional: fatos, dimensões, estrela, floco de neve e Slowly Changing Dimensions (SCD)"},
    {"c": "E1.06", "m": "Específicos", "d": "1. Fundamentos, Arquitetura, Modelagem e Bancos de Dados", "q": 10, "p": "Alta", "t": "Bancos relacionais e NoSQL (documentos, chave-valor, colunar, grafos, séries temporais, distribuídos/in-memory)"},
    {"c": "E1.07", "m": "Específicos", "d": "1. Fundamentos, Arquitetura, Modelagem e Bancos de Dados", "q": 10, "p": "Alta", "t": "Transações, propriedades ACID, concorrência, bloqueios, recuperação, índices e particionamento"},
    {"c": "E1.08", "m": "Específicos", "d": "1. Fundamentos, Arquitetura, Modelagem e Bancos de Dados", "q": 10, "p": "Alta", "t": "SQL completo (DDL, DML, DQL, DCL): joins, subconsultas, CTEs, window functions, views, planos e otimização"},
    {"c": "E2.01", "m": "Específicos", "d": "2. Programação e Engenharia de Software Aplicada a Dados", "q": 6, "p": "Alta", "t": "Lógica de programação, algoritmos, complexidade, estruturas de dados, busca, ordenação e hashing"},
    {"c": "E2.02", "m": "Específicos", "d": "2. Programação e Engenharia de Software Aplicada a Dados", "q": 6, "p": "Média", "t": "Paradigmas: funções, módulos, orientação a objetos e programação funcional"},
    {"c": "E2.03", "m": "Específicos", "d": "2. Programação e Engenharia de Software Aplicada a Dados", "q": 6, "p": "Alta", "t": "Python para dados: NumPy, pandas, SciPy, statsmodels, scikit-learn, arquivos, APIs, exceções e otimização"},
    {"c": "E2.04", "m": "Específicos", "d": "2. Programação e Engenharia de Software Aplicada a Dados", "q": 6, "p": "Alta", "t": "Programação em R: tidyverse (dplyr, tidyr, readr, purrr), data.table, ggplot2, Shiny, caret, tidymodels, forecast, survival, mlr3"},
    {"c": "E2.05", "m": "Específicos", "d": "2. Programação e Engenharia de Software Aplicada a Dados", "q": 6, "p": "Média", "t": "Git: repositórios, commits, branches, merges, pull requests, code review e resolução de conflitos"},
    {"c": "E2.06", "m": "Específicos", "d": "2. Programação e Engenharia de Software Aplicada a Dados", "q": 6, "p": "Alta", "t": "Testes (unitários, integração, regressão, qualidade de dados), reprodutibilidade, CI/CD, Docker e Kubernetes"},
    {"c": "E3.01", "m": "Específicos", "d": "3. Engenharia, Integração e Processamento de Dados", "q": 8, "p": "Alta", "t": "ETL e ELT; extração, transformação, carga, validação, reconciliação e CDC (captura de alterações)"},
    {"c": "E3.02", "m": "Específicos", "d": "3. Engenharia, Integração e Processamento de Dados", "q": 8, "p": "Alta", "t": "Pipelines em lote, tempo real e streaming; orquestração, agendamento e Apache Airflow"},
    {"c": "E3.03", "m": "Específicos", "d": "3. Engenharia, Integração e Processamento de Dados", "q": 8, "p": "Alta", "t": "Integração via arquivos, APIs REST, mensageria e eventos; CSV, JSON, XML, Parquet; Apache Kafka"},
    {"c": "E3.04", "m": "Específicos", "d": "3. Engenharia, Integração e Processamento de Dados", "q": 8, "p": "Alta", "t": "Big Data e Apache Spark: RDD, DataFrame, Spark SQL, particionamento, shuffle e lazy evaluation"},
    {"c": "E3.05", "m": "Específicos", "d": "3. Engenharia, Integração e Processamento de Dados", "q": 8, "p": "Média", "t": "Ecossistema Hadoop: HDFS, MapReduce, YARN e Hive"},
    {"c": "E3.06", "m": "Específicos", "d": "3. Engenharia, Integração e Processamento de Dados", "q": 8, "p": "Alta", "t": "Observabilidade de pipelines (logs, métricas, alertas, tracing), idempotência, resiliência e DataOps"},
    {"c": "E3.07", "m": "Específicos", "d": "3. Engenharia, Integração e Processamento de Dados", "q": 8, "p": "Média", "t": "Computação em nuvem: modelos de serviço/implantação, serviços analíticos gerenciados, serverless e FinOps"},
    {"c": "E4.01", "m": "Específicos", "d": "4. Probabilidade, Estatística, Econometria e Inferência", "q": 10, "p": "Média", "t": "Estatística descritiva: variáveis, escalas, medidas de posição, dispersão, forma, associação e frequências"},
    {"c": "E4.02", "m": "Específicos", "d": "4. Probabilidade, Estatística, Econometria e Inferência", "q": 10, "p": "Alta", "t": "Probabilidade, condicionada, independência, Teorema de Bayes; distribuições (Normal, Binomial, Poisson, t, Qui²)"},
    {"c": "E4.03", "m": "Específicos", "d": "4. Probabilidade, Estatística, Econometria e Inferência", "q": 10, "p": "Alta", "t": "Amostragem, viés, estimação pontual/intervalar, testes paramétricos e não paramétricos, p-valor, erros I/II e poder"},
    {"c": "E4.04", "m": "Específicos", "d": "4. Probabilidade, Estatística, Econometria e Inferência", "q": 10, "p": "Alta", "t": "Econometria: regressão linear simples/múltipla, regressão logística, GLM, pressupostos, resíduos, multicolinearidade e painel"},
    {"c": "E4.05", "m": "Específicos", "d": "4. Probabilidade, Estatística, Econometria e Inferência", "q": 10, "p": "Alta", "t": "Séries temporais: tendência, sazonalidade, estacionariedade e modelos ARIMA"},
    {"c": "E4.06", "m": "Específicos", "d": "4. Probabilidade, Estatística, Econometria e Inferência", "q": 10, "p": "Alta", "t": "Análise de sobrevivência: censura, Kaplan-Meier e modelo de riscos proporcionais de Cox"},
    {"c": "E4.07", "m": "Específicos", "d": "4. Probabilidade, Estatística, Econometria e Inferência", "q": 10, "p": "Alta", "t": "Inferência causal: Propensity Score Matching, Diferenças-em-Diferenças (DiD), RDD e Controle Sintético"},
    {"c": "E4.08", "m": "Específicos", "d": "4. Probabilidade, Estatística, Econometria e Inferência", "q": 10, "p": "Alta", "t": "Desenho de experimentos, testes A/B, reamostragem e Teoria de Valores Extremos (GEV, Pareto, limiar POT)"},
    {"c": "E5.01", "m": "Específicos", "d": "5. Análise, Inteligência de Negócios e Visualização de Dados", "q": 6, "p": "Alta", "t": "Análise exploratória (EDA): padrões, tendências, anomalias, dados ausentes/extremos, normalização e padronização"},
    {"c": "E5.02", "m": "Específicos", "d": "5. Análise, Inteligência de Negócios e Visualização de Dados", "q": 6, "p": "Média", "t": "Formulação de hipóteses analíticas e construção/validação de KPIs (resultado, processo, risco, eficácia/eficiência/efetividade)"},
    {"c": "E5.03", "m": "Específicos", "d": "5. Análise, Inteligência de Negócios e Visualização de Dados", "q": 6, "p": "Média", "t": "Percepção visual, escolha de gráficos, escalas, eixos, cores, acessibilidade e prevenção de distorções"},
    {"c": "E5.04", "m": "Específicos", "d": "5. Análise, Inteligência de Negócios e Visualização de Dados", "q": 6, "p": "Alta", "t": "Business Intelligence e Power BI: modelagem, relacionamentos, medidas, DAX e painéis (operacional a estratégico)"},
    {"c": "E5.05", "m": "Específicos", "d": "5. Análise, Inteligência de Negócios e Visualização de Dados", "q": 6, "p": "Complementar", "t": "Storytelling com dados, comunicação de incertezas/riscos e avaliação crítica de produtos analíticos"},
    {"c": "E6.01", "m": "Específicos", "d": "6. Aprendizado de Máquina, Ciência de Dados e IA", "q": 8, "p": "Alta", "t": "Paradigmas (supervisionado, não supervisionado, semissupervisionado, reforço) e pré-processamento / prevenção de data leakage"},
    {"c": "E6.02", "m": "Específicos", "d": "6. Aprendizado de Máquina, Ciência de Dados e IA", "q": 8, "p": "Alta", "t": "Modelos clássicos: Regressão Linear/Logística, k-NN, Naive Bayes, SVM, Árvores, Random Forest, XGBoost, LightGBM, k-means, DBSCAN, PCA"},
    {"c": "E6.03", "m": "Específicos", "d": "6. Aprendizado de Máquina, Ciência de Dados e IA", "q": 8, "p": "Alta", "t": "Validação cruzada, hiperparâmetros, regularização L1/L2, viés-variância, métricas (F1, ROC-AUC, PR-AUC, RMSE) e desbalanceamento"},
    {"c": "E6.04", "m": "Específicos", "d": "6. Aprendizado de Máquina, Ciência de Dados e IA", "q": 8, "p": "Alta", "t": "Interpretabilidade/SHAP, mitigação de vieses e MLOps/MLflow (experimentos, versionamento, deploy, data/concept drift)"},
    {"c": "E6.05", "m": "Específicos", "d": "6. Aprendizado de Máquina, Ciência de Dados e IA", "q": 8, "p": "Alta", "t": "Deep Learning e NLP: redes neurais, backpropagation, CNN, RNN, PyTorch; TF-IDF, NER, Transformers e atenção"},
    {"c": "E6.06", "m": "Específicos", "d": "6. Aprendizado de Máquina, Ciência de Dados e IA", "q": 8, "p": "Alta", "t": "LLMs, fine-tuning, alinhamento, embeddings, busca semântica, bancos vetoriais e RAG (chunking, reranking, grounding)"},
    {"c": "E6.07", "m": "Específicos", "d": "6. Aprendizado de Máquina, Ciência de Dados e IA", "q": 8, "p": "Alta", "t": "Engenharia de prompts, agentes de IA, ferramentas, memória, multiagentes, IA multimodal/difusão e benchmarks"},
    {"c": "E6.08", "m": "Específicos", "d": "6. Aprendizado de Máquina, Ciência de Dados e IA", "q": 8, "p": "Alta", "t": "Segurança em IA Generativa: alucinações, prompt injection, vazamento de dados, guardrails e supervisão humana"},
    {"c": "E7.01", "m": "Específicos", "d": "7. Qualidade, Governança, Privacidade, Segurança, Ética e IA Responsável", "q": 6, "p": "Alta", "t": "Dimensões da qualidade de dados, perfilamento, limpeza, reconciliação, causa-raiz e trilhas de auditoria"},
    {"c": "E7.02", "m": "Específicos", "d": "7. Qualidade, Governança, Privacidade, Segurança, Ética e IA Responsável", "q": 6, "p": "Alta", "t": "Governança de dados e DAMA-DMBOK: data owner, data steward, custodiante, MDM, catálogo, linhagem e produtos de dados"},
    {"c": "E7.03", "m": "Específicos", "d": "7. Qualidade, Governança, Privacidade, Segurança, Ética e IA Responsável", "q": 6, "p": "Alta", "t": "Governança de modelos analíticos e de IA: risco de modelos, validação, monitoramento e prestação de contas"},
    {"c": "E7.04", "m": "Específicos", "d": "7. Qualidade, Governança, Privacidade, Segurança, Ética e IA Responsável", "q": 6, "p": "Alta", "t": "LGPD (Lei 13.709/2018): princípios, bases legais, direitos, agentes, DPO, incidentes; Privacy by Design e anonimização"},
    {"c": "E7.05", "m": "Específicos", "d": "7. Qualidade, Governança, Privacidade, Segurança, Ética e IA Responsável", "q": 6, "p": "Alta", "t": "Segurança da informação: CIDAN, criptografia, RBAC/ABAC, privilégio mínimo, Zero Trust e normas ISO/IEC 27001 e 27002"},
    {"c": "E7.06", "m": "Específicos", "d": "7. Qualidade, Governança, Privacidade, Segurança, Ética e IA Responsável", "q": 6, "p": "Média", "t": "Ética e IA responsável: equidade, explicabilidade, supervisão humana e avaliação de impacto algorítmico"},
    {"c": "E8.01", "m": "Específicos", "d": "8. Inteligência de Decisão, Setor Público e Contexto Institucional", "q": 6, "p": "Média", "t": "Estruturação de problemas, tradução de negócio em perguntas analíticas, cenários, sensibilidade e análise multicritério"},
    {"c": "E8.02", "m": "Específicos", "d": "8. Inteligência de Decisão, Setor Público e Contexto Institucional", "q": 6, "p": "Alta", "t": "Pesquisa operacional, otimização, simulação, análises preditiva/prescritiva e decisão sob risco e incerteza"},
    {"c": "E8.03", "m": "Específicos", "d": "8. Inteligência de Decisão, Setor Público e Contexto Institucional", "q": 6, "p": "Média", "t": "Adm. Pública, governo digital, gestão de riscos, gestão por resultados e ciclo/avaliação de políticas públicas"},
    {"c": "E8.04", "m": "Específicos", "d": "8. Inteligência de Decisão, Setor Público e Contexto Institucional", "q": 6, "p": "Alta", "t": "Aplicações de dados e IA em supervisão, regulação, fiscalização e estabilidade financeira; cultura de dados"},
    {"c": "E8.05", "m": "Específicos", "d": "8. Inteligência de Decisão, Setor Público e Contexto Institucional", "q": 6, "p": "Média", "t": "Gestão de Projetos, Gerenciamento de Processos, Planejamento Estratégico e Monitoramento de Indicadores"},
]

WEEKS_PLAN = [
    {"w": "S01", "p": "28/12–03/01", "f": "Fase 1: Base & Núcleo", "e": "E1: Arquitetura, MER, Normalização, OLAP clássico e Dimensional | E4: Descritiva e Probabilidade", "g": "Português 2026 (Semântica #1, Morfologia & Interpretação) + Inglês", "m": "Montar os 12 cadernos + ler Dossiê FGV 2024–2026", "meta": 120},
    {"w": "S02", "p": "04/01–10/01", "f": "Fase 1: Base & Núcleo", "e": "E1: Bancos Relacionais, ACID, Índices e SQL (Joins/CTEs) | E4: Amostragem e Testes de Hipóteses", "g": "Português (Palavra 'se'/verbos/coesão) + RLM (Condicional/Quantificadores)", "m": "Inscrição BCB (abre 04/01) + baterias SQL e PT FGV 2026", "meta": 140},
    {"w": "S03", "p": "11/01–17/01", "f": "Fase 1: Base & Núcleo", "e": "E1: SQL Avançado (Window Functions/Otimização) e NoSQL | E4: Regressão Linear, Logística e GLM", "g": "Português (Ortografia/Reescrita) + Legislação (Lei 8.112/90 casos)", "m": "Revisão 7d + caderno FGV de Estatística e SQL", "meta": 150},
    {"w": "S04", "p": "18/01–24/01", "f": "Fase 1: Base & Núcleo", "e": "E3: ETL/ELT, CDC, Pipelines e Airflow | E4: Painel, Cointegração Engle-Granger/ADF e ARIMA", "g": "Português (Semântica/Concordância/Crase) + Inglês", "m": "1º Mini-Simulado Diagnóstico (45q) + Caderno 04 (Defaults Py/R)", "meta": 160},
    {"w": "S05", "p": "25/01–31/01", "f": "Fase 1: Base & Núcleo", "e": "E3: Kafka e Spark (lazy transformações vs eager ações, lineage) | E4: Cox e Causalidade (DiD/RDD)", "g": "Português (Reescrita/Regência) + Legislação (Lei 8.429/92 art. 17)", "m": "1ª Discursiva 30L cronometrada (foco Seleção Vocabular −0,5/erro)", "meta": 160},
    {"w": "S06", "p": "01/02–07/02", "f": "Fase 1: Base & Núcleo", "e": "E3: Hadoop/Hive, Observabilidade, DataOps e Nuvem | E4: Testes A/B e Valores Extremos (GEV/Pareto)", "g": "RLM (Proporcionalidade/Combinatória) + Inglês", "m": "Conferir GRU (até 05/02) + resolver ALEGO 2026 (Ciência Dados) + 1 Disc.", "meta": 170},
    {"w": "S07", "p": "08/02–14/02", "f": "Fase 1: Base & Núcleo", "e": "E6: ML (IsolationForest, XGBoost, Keras Dense/Dropout) | E2: Defaults pandas ddof=1 vs NumPy ddof=0", "g": "Legislação (Lei 12.846/13 casos) + Português FGV Top 3 2026", "m": "Resolver CVM 2024 Perfil 7 (espelho real) + 1 Discursiva cronometrada", "meta": 180},
    {"w": "S08", "p": "15/02–21/02", "f": "Fase 1: Base & Núcleo", "e": "E6: SHAP, MLOps (Drift vs out-of-range), PyTorch eval() e BPE/WordPiece | E2: dplyr vs pandas", "g": "RLM (Variação %/Gráficos) + Revisão Gerais", "m": "Simulado Completo 1 (90q manhã + 2 Discursivas Inéditas tarde)", "meta": 180},
    {"w": "S09", "p": "22/02–28/02", "f": "Fase 2: Consolidação", "e": "E6: LLMs, NLTK/stop words, RAG Híbrido/RRF, Agentes e Guardrails | E2: Git, Testes, Docker e K8s", "g": "Português (Semântica + Morfologia FGV 2026) + Inglês", "m": "Resolver DATAPREV 2026 (Int. Info) + 2 Discursivas (RAG/LGPD + Eng.)", "meta": 200},
    {"w": "S10", "p": "01/03–07/03", "f": "Fase 2: Consolidação", "e": "E5: OLAP, EDA, KPIs, Power BI/DAX e REST APIs/Embedded | E7: Qualidade (Validade) e DAMA-DMBOK", "g": "Legislação (Casos concretos + LAI art. 31) + RLM", "m": "2 Discursivas (Governança/Qualidade + BI/KPIs) com revisão −0,5/erro", "meta": 200},
    {"w": "S11", "p": "08/03–14/03", "f": "Fase 2: Consolidação", "e": "E7: LGPD (arts. 20/23 + LAI 31), Pseudonimização vs Privacidade Diferencial, Zero Trust e ISO 27001/02", "g": "Português (Ortografia/Tipologia) + Inglês financeiro", "m": "2 Discursivas (Privacidade Diferencial/LGPD + Risco de Modelo)", "meta": 210},
    {"w": "S12", "p": "15/03–21/03", "f": "Fase 2: Consolidação", "e": "E8: Pesquisa Operacional, Análise Multicritério, Políticas Públicas, Supervisão BCB e Gestão de Projetos", "g": "Revisão Geral das 4 matérias do Módulo I", "m": "Simulado Completo 2 (90q + 2 Discursivas no horário oficial)", "meta": 220},
    {"w": "S13", "p": "22/03–28/03", "f": "Fase 3: Reta Final", "e": "Revisão ativa focada nos 4 pilares (E1, E3, E4, E6 = 36q) + Caderno de Erros", "g": "Caderno de Erros de Português, Inglês e RLM", "m": "2 Discursivas (estilo parecer técnico BCB) + 100% questões", "meta": 240},
    {"w": "S14", "p": "29/03–04/04", "f": "Fase 3: Reta Final", "e": "Revisão de E2, E5, E7 e E8 + Decoreba estratégica (SQL, fórmulas estatísticas, LGPD, DAX, Docker)", "g": "Revisão seca das Leis 8.112, 8.429, 12.846 + Português", "m": "Simulado Completo 3 (ensaio geral 5h manhã + 4h tarde)", "meta": 240},
    {"w": "S15", "p": "05/04–11/04", "f": "Fase 3: Semana da Prova", "e": "Revisão leve de mapas mentais, erros críticos e estruturas de discursiva (sem matéria nova)", "g": "Conferir local de prova (05/04) + revisão leve", "m": "Descanso no sábado (10/04) | PROVA NO DOMINGO 11/04/2027", "meta": 80},
]


def _infer_discipline(filename: str, section_hint: str = "") -> str:
    txt = f"{filename} {section_hint}"
    checks = [
        ("Portugues", "Língua Portuguesa"),
        ("Língua Portuguesa", "Língua Portuguesa"),
        ("Ingles", "Língua Inglesa"),
        ("Língua Inglesa", "Língua Inglesa"),
        ("RLM", "Raciocínio Lógico Matemático"),
        ("Raciocínio Lógico", "Raciocínio Lógico Matemático"),
        ("Legislacao", "Legislação e Ética"),
        ("Legislação e Ética", "Legislação e Ética"),
        ("E1", "1. Fundamentos, Arquitetura, Modelagem e Bancos de Dados"),
        ("E2", "2. Programação e Engenharia de Software Aplicada a Dados"),
        ("E3", "3. Engenharia, Integração e Processamento de Dados"),
        ("E4", "4. Probabilidade, Estatística, Econometria e Inferência"),
        ("E5", "5. Análise, Inteligência de Negócios e Visualização de Dados"),
        ("E6", "6. Aprendizado de Máquina, Ciência de Dados e IA"),
        ("E7", "7. Qualidade, Governança, Privacidade, Segurança, Ética e IA Responsável"),
        ("E8", "8. Inteligência de Decisão, Setor Público e Contexto Institucional"),
        ("LLMs_RAG", "6. Aprendizado de Máquina, Ciência de Dados e IA"),
        ("DataMesh", "1. Fundamentos, Arquitetura, Modelagem e Bancos de Dados"),
        ("Inferencia_Causal", "4. Probabilidade, Estatística, Econometria e Inferência"),
    ]
    for key, label in checks:
        if key in txt:
            return label
    return "Geral"


def _split_options(body: str) -> tuple[str, list[dict[str, str]]]:
    lines = body.strip().splitlines()
    stem_lines: list[str] = []
    opts: list[dict[str, str]] = []
    cur_letter: str | None = None
    cur_text: list[str] = []
    in_code = False

    for line in lines:
        if line.strip().startswith("```"):
            in_code = not in_code
        m = None if in_code else re.match(r"^(?:-\s*\*\*([A-E])\)\*\*|([A-E])\))\s*(.+)$", line)
        if m:
            if cur_letter is not None:
                opts.append({"letter": cur_letter, "text": " ".join(cur_text).strip()})
            cur_letter = m.group(1) or m.group(2)
            cur_text = [m.group(3).strip()]
        elif cur_letter is not None:
            if line.strip() == "---":
                continue
            cur_text.append(line.strip())
        else:
            if line.strip() != "---":
                stem_lines.append(line)

    if cur_letter is not None:
        opts.append({"letter": cur_letter, "text": " ".join(cur_text).strip()})

    return "\n".join(stem_lines).strip(), opts


def _parse_notebook(fp: Path, source_group: str) -> list[dict[str, Any]]:
    raw = fp.read_text(encoding="utf-8")
    fname = fp.name
    disc = _infer_discipline(fname)

    # Split objective part vs gabarito
    gab_match = re.search(r"^##\s+(?:(?:Parte\s+(?:III|3))\s+[—-]\s+)?Gabarito.*", raw, re.M)
    obj_part = raw[:gab_match.start()] if gab_match else raw
    gab_part = raw[gab_match.start():] if gab_match else ""

    # Parse answers and explanations from gabarito
    answers: dict[str, str] = {}
    comments: dict[str, str] = {}
    # Row patterns from markdown tables: horizontal (`| **Resposta** | **C** |`) or vertical (`| **01** | **A** | ...`)
    tbl_lines = [l for l in gab_part.splitlines() if l.strip().startswith("|")]
    q_nums: list[str] = []
    for tl in tbl_lines:
        cells = [c.strip().strip("*") for c in tl.strip("|").split("|")]
        if cells and cells[0].lower().startswith("quest"):
            q_nums = [c.zfill(2) for c in cells[1:]]
        elif cells and cells[0].lower().startswith("respost") and q_nums:
            for qn, ans in zip(q_nums, cells[1:]):
                if ans in "ABCDE":
                    answers[qn] = ans
        elif len(cells) >= 2 and re.fullmatch(r"\d{2}", cells[0]) and cells[1] in "ABCDE":
            answers[cells[0]] = cells[1]

    for cm in re.finditer(r"^- \*\*Q?(\d{2})\s*(?:\(([A-E])[^)]*\)|[—-]\s*([A-E])):\*\*\s*(.+)$", gab_part, re.M):
        qn, ans, txt = cm.group(1), (cm.group(2) or cm.group(3)), cm.group(4).strip()
        answers.setdefault(qn, ans)
        comments[qn] = txt

    # Extract shared texts (e.g. English Text I / Text II)
    shared_blocks: dict[str, str] = {}
    text_headers = list(re.finditer(r"^##\s+(Text\s+[IVX]+\s*\(Questions\s+(\d+)\s+to\s+(\d+)\))\s*\n((?:>.*\n?)+)", obj_part, re.M))
    for th in text_headers:
        q_start, q_end = int(th.group(2)), int(th.group(3))
        passage = "\n".join(l.lstrip("> ").rstrip() for l in th.group(4).strip().splitlines())
        for n in range(q_start, q_end + 1):
            shared_blocks[f"{n:02d}"] = f"**{th.group(1)}**\n\n{passage}"

    q_matches = list(re.finditer(r"^###\s+Questão\s+(\d+)(?:\s*[—-]\s*(.+?)|\s*\((.+)\))?\s*$", obj_part, re.M))
    items: list[dict[str, Any]] = []
    for i, qm in enumerate(q_matches):
        qn = qm.group(1).zfill(2)
        topic = (qm.group(2) or qm.group(3) or disc).strip()
        q_disc = _infer_discipline(topic) if disc == "Geral" else disc
        start = qm.end()
        end = q_matches[i + 1].start() if i + 1 < len(q_matches) else len(obj_part)
        block = obj_part[start:end]
        # Stop before Parte II/4 Discursiva if last objective question
        disc_cut = re.search(r"^##\s+Parte\s+(?:II|4)\b", block, re.M)
        if disc_cut:
            block = block[:disc_cut.start()]
        stem_md, opts = _split_options(block)
        shared = shared_blocks.get(qn, "")
        full_stem_md = f"{shared}\n\n{stem_md}".strip() if shared else stem_md
        items.append({
            "id": f"{fname}::{qn}",
            "num": int(qn),
            "source_group": source_group,
            "source_file": fname,
            "discipline": q_disc,
            "topic": topic,
            "stem_html": MD.render(full_stem_md),
            "stem_text": re.sub(r"\s+", " ", full_stem_md)[:220],
            "options": [{"letter": o["letter"], "html": MD.renderInline(o["text"])} for o in opts],
            "answer": answers.get(qn, ""),
            "explanation_html": MD.render(comments.get(qn, "")),
        })
    return items


def _parse_simulado(fp: Path, sim_name: str) -> list[dict[str, Any]]:
    raw = fp.read_text(encoding="utf-8")
    gab_m = re.search(r"^##\s+GABARITO.*", raw, re.M)
    obj_part = raw[:gab_m.start()] if gab_m else raw
    gab_part = raw[gab_m.start():] if gab_m else ""

    answers: dict[str, str] = {}
    comments: dict[str, str] = {}

    # Format A: Mini-Simulado table `| 01 | **C** | PT | Comment |`
    for m in re.finditer(r"^\|\s*(\d{2})\s*\|\s*\*\*([A-E])\*\*\s*\|\s*([^|]+)\|\s*(.+?)\s*\|$", gab_part, re.M):
        qn, ans, _, comm = m.group(1), m.group(2), m.group(3), m.group(4)
        answers[qn] = ans
        comments[qn] = comm.strip()

    # Format B: Simulado 90q grid `| **01** | **C** | **11** | **B** ...`
    for m in re.finditer(r"\*\*(\d{2})\*\*\s*\|\s*\*\*([A-E])\*\*", gab_part):
        answers[m.group(1)] = m.group(2)
    for m in re.finditer(r"^\s*-\s*\*\*(\d{2})\s*[—-]\s*([A-E]):\*\*\s*(.+)$", gab_part, re.M):
        comments[m.group(1)] = m.group(3).strip()
    for m in re.finditer(r"\*\*(\d{2})-([A-E])\*\*\s*\(([^)]+)\)", gab_part):
        comments.setdefault(m.group(1), m.group(3).strip())

    # Capture section headings (disciplines) and shared texts
    sec_headers = list(re.finditer(r"^###\s+([^\n]+)", obj_part, re.M))
    shared_blocks: dict[str, str] = {}
    for tm in re.finditer(
        r"^\*\*(Text(?:o(?:\s+Base|\s+[IVX]+)?|\s+[IVX]+)\s*\((?:Questões|Questions)\s+(\d+)\s+(?:e|a|to)\s+(\d+)\)):?\*\*\s*\n((?:>.*\n?)+)",
        obj_part,
        re.M,
    ):
        title, s_q, e_q = tm.group(1), int(tm.group(2)), int(tm.group(3))
        passage = "\n".join(l.lstrip("> ").rstrip() for l in tm.group(4).strip().splitlines())
        for n in range(s_q, e_q + 1):
            shared_blocks[f"{n:02d}"] = f"**{title}**\n\n{passage}"

    q_matches = list(re.finditer(r"^\*\*(\d{2})\.\*\*\s*", obj_part, re.M))
    items: list[dict[str, Any]] = []
    for i, qm in enumerate(q_matches):
        qn = qm.group(1)
        pos = qm.start()
        sec_title = ""
        for sh in sec_headers:
            if sh.start() < pos:
                sec_title = sh.group(1)
            else:
                break
        disc = _infer_discipline("", sec_title)
        start = qm.end()
        end = q_matches[i + 1].start() if i + 1 < len(q_matches) else len(obj_part)
        block = obj_part[start:end]
        # Strip next shared text header or next section header from end of block
        cut = re.search(r"^(?:##|###|\*\*Text(?:o|\s+[IVX]+)\b)", block, re.M)
        if cut:
            block = block[:cut.start()]
        stem_md, opts = _split_options(block)
        shared = shared_blocks.get(qn, "")
        full_stem_md = f"{shared}\n\n{stem_md}".strip() if shared else stem_md
        items.append({
            "id": f"{fp.name}::{qn}",
            "num": int(qn),
            "source_group": sim_name,
            "source_file": fp.name,
            "discipline": disc,
            "topic": sec_title,
            "stem_html": MD.render(full_stem_md),
            "stem_text": re.sub(r"\s+", " ", full_stem_md)[:220],
            "options": [{"letter": o["letter"], "html": MD.renderInline(o["text"])} for o in opts],
            "answer": answers.get(qn, ""),
            "explanation_html": MD.render(comments.get(qn, "")),
        })
    return items


def load_all_questions() -> list[dict[str, Any]]:
    questions: list[dict[str, Any]] = []
    for p in sorted((BASE_DIR / "Cadernos_FGV").glob("[0-1]*.md")):
        if p.name.startswith("00_"):
            continue
        questions.extend(_parse_notebook(p, "Cadernos FGV"))
    for p in sorted((BASE_DIR / "Cadernos_Ineditos_FGV").glob("*.md")):
        questions.extend(_parse_notebook(p, "Cadernos Inéditos"))
    mini = BASE_DIR / "Simulados" / "01_Mini_Simulado_Diagnostico_45q_FGV.md"
    if mini.exists():
        questions.extend(_parse_simulado(mini, "Mini-Simulado 45q"))
    sim1 = BASE_DIR / "Simulados" / "02_Simulado_Completo_01_Objetiva_90q_FGV.md"
    if sim1.exists():
        questions.extend(_parse_simulado(sim1, "Simulado Completo 01 (90q)"))
    return questions


def load_all_flashcards() -> list[dict[str, Any]]:
    fp = BASE_DIR / "Flashcards_Anki" / "BCB_2026_Auditor_Inteligencia_Dados_Anki.txt"
    cards: list[dict[str, Any]] = []
    if not fp.exists():
        return cards
    idx = 0
    for line in fp.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) == 3:
            idx += 1
            cards.append({
                "id": f"anki_{idx:03d}",
                "front": parts[0].strip(),
                "back": parts[1].strip(),
                "tag": parts[2].strip(),
            })
    return cards


def list_library_docs() -> list[dict[str, str]]:
    docs: list[dict[str, str]] = []
    groups = [
        ("Sistema & Guias", ["00_SISTEMA_DE_ESTUDOS_BCB_2026.md", "Guia_Cadernos_Questoes_FGV_BCB_2026.md"]),
        ("Guias Teóricos (Anexo I)", sorted(glob.glob(str(BASE_DIR / "Guias_Teoricos/*.md")))),
        ("Resumos Estratégicos", sorted(glob.glob(str(BASE_DIR / "Resumos_Estrategicos/*.md")))),
        ("Discursiva", sorted(glob.glob(str(BASE_DIR / "Discursiva/*.md")))),
        ("Simulados (Guias & Discursiva)", [
            "Simulados/00_Guia_e_Diagnostico_Simulados.md",
            "Simulados/03_Simulado_Completo_01_Discursiva_2q_FGV.md",
            "Simulados/Simulado_01_Discursiva_Inedita_BCB_FGV.md",
        ]),
        ("Videoaulas (Roteiros)", ["Videoaulas/Roteiros_e_Guia_12_Videoaulas_BCB.md"]),
        ("Podcasts (Guia)", ["Podcasts/Guia_Podcasts_Auditor_BCB_2026.md"]),
    ]
    for grp, items in groups:
        for item in items:
            p = BASE_DIR / item if not os.path.isabs(item) else Path(item)
            if p.exists():
                rel = str(p.relative_to(BASE_DIR))
                first_h1 = p.read_text(encoding="utf-8").splitlines()[0].lstrip("# ").strip()
                docs.append({"id": rel, "group": grp, "title": first_h1 or p.stem, "filename": p.name})
    return docs


def render_doc_html(rel_path: str) -> dict[str, str] | None:
    target = (BASE_DIR / rel_path).resolve()
    if not str(target).startswith(str(BASE_DIR.resolve())) or not target.exists() or target.suffix != ".md":
        return None
    raw = target.read_text(encoding="utf-8")
    return {"id": rel_path, "html": MD.render(raw), "raw": raw}


def load_essay_prompts() -> list[dict[str, str]]:
    prompts: list[dict[str, str]] = []
    # Load the 5 full model essays from Discursiva/01_Banco_Temas_e_Modelos_Nota_20.md
    bank_fp = BASE_DIR / "Discursiva" / "01_Banco_Temas_e_Modelos_Nota_20.md"
    if bank_fp.exists():
        txt = bank_fp.read_text(encoding="utf-8")
        for m in re.finditer(
            r"^###\s+(Modelo\s+\d+\s+[—-]\s+[^\n]+)\n\*\*Tema[^:]*:\*\*\s*([^\n]+)\n+```text\n(.*?)\n```",
            txt,
            re.M | re.S,
        ):
            prompts.append({
                "id": f"modelo_{len(prompts)+1:02d}",
                "title": m.group(1).strip(),
                "prompt": m.group(2).strip(),
                "model_answer": m.group(3).strip(),
                "source": "Banco Discursiva Nota 20",
            })
        # Also parse the 10 extra themes table
        for m in re.finditer(
            r"^\|\s*\*\*(\d{2})\*\*\s*\|\s*\*\*([^|]+)\*\*\s*\|\s*([^|]+)\|\s*([^|]+)\|$",
            txt,
            re.M,
        ):
            prompts.append({
                "id": f"extra_{m.group(1)}",
                "title": f"Tema Extra {m.group(1)} ({m.group(2).strip()})",
                "prompt": f"{m.group(3).strip()} — Quesitos obrigatórios: {m.group(4).strip()}",
                "model_answer": f"Esqueleto recomendado:\n{m.group(4).strip()}",
                "source": "Banco Discursiva (10 Temas Extras)",
            })
    # Also include the 2 questions from Simulado Completo 01 Discursiva
    sim_disc = BASE_DIR / "Simulados" / "03_Simulado_Completo_01_Discursiva_2q_FGV.md"
    if sim_disc.exists():
        txt = sim_disc.read_text(encoding="utf-8")
        for qn in ("01", "02"):
            qm = re.search(rf"## QUESTÃO DISCURSIVA {qn}[^\n]*\n+(.*?)(?=\n---|\n## ESPELHO)", txt, re.S)
            rm = re.search(rf"#### Redação-Modelo — Questão {qn}[^\n]*\n```text\n(.*?)\n```", txt, re.S)
            if qm:
                prompts.append({
                    "id": f"sim1_d{qn}",
                    "title": f"Simulado Completo 01 — Discursiva Q{qn}",
                    "prompt": qm.group(1).strip(),
                    "model_answer": rm.group(1).strip() if rm else "",
                    "source": "Simulado Completo 01",
                })
    # Also include the 2 unpublished FGV 2026-style simulated essays + Padrão Nota 20
    sim_ined = BASE_DIR / "Simulados" / "Simulado_01_Discursiva_Inedita_BCB_FGV.md"
    if sim_ined.exists():
        txt = sim_ined.read_text(encoding="utf-8")
        sections = re.split(r"(?=^## Questão Discursiva \d+)", txt, flags=re.M)
        for sec in sections:
            hm = re.match(r"^## Questão Discursiva (\d+)\s*[—-]\s*([^\n]+)", sec)
            if not hm:
                continue
            qn, qtitle = hm.group(1), hm.group(2).strip()
            pm = re.search(r"\*\*Situação-Problema:\*\*\s*(.*?)(?=\n---|\n### Espelho)", sec, re.S)
            em = re.search(r"### Espelho Oficial.*?(?=\n### Padrão)", sec, re.S)
            mm = re.search(r"### Padrão de Resposta Nota 20[^\n]*\n+((?:>.*\n?|\s*\n)*)", sec, re.S)
            model_txt = ""
            if mm:
                model_txt = "\n".join(l.lstrip("> ").rstrip() for l in mm.group(1).strip().splitlines()).strip()
            espelho_txt = em.group(0).strip() if em else ""
            full_model = f"{model_txt}\n\n{espelho_txt}".strip()
            if pm:
                prompts.append({
                    "id": f"sim_ined_d{qn}",
                    "title": f"Simulado Discursivo Inédito — Q{qn}: {qtitle}",
                    "prompt": pm.group(1).strip(),
                    "model_answer": full_model,
                    "source": "Simulado Discursivo Inédito",
                })
    # Also include Parte 4 Mini-Discursiva from Caderno 04 (Defaults Python/R)
    c4_fp = BASE_DIR / "Cadernos_Ineditos_FGV" / "04_Caderno_FGV_Defaults_Python_R_e_Espelho_CVM_ALEGO_DATAPREV.md"
    if c4_fp.exists():
        txt = c4_fp.read_text(encoding="utf-8")
        m4 = re.search(r"^## Parte 4\s*[—-]\s*([^\n]+)\n+\*\*Enunciado:\*\*\s*(.*)$", txt, re.M | re.S)
        if m4:
            prompts.append({
                "id": "c4_disc_01",
                "title": f"Caderno 04 — {m4.group(1).strip()}",
                "prompt": m4.group(2).strip(),
                "model_answer": "Foco do Dossiê FGV (−0,5 pt/erro em Seleção Vocabular): 1 parágrafo por quesito, sem introdução genérica, citando ruído/out-of-range vs. Data Drift (PSI/KS) vs. Concept Drift, ddof=1 (pandas) vs. ddof=0 (NumPy), na.rm=FALSE (R), model.eval()+torch.no_grad() e LGPD art. 13 §4º (pseudonimização) + privacidade diferencial.",
                "source": "Caderno 04 (Espelho CVM/ALEGO/DATAPREV)",
            })
    return prompts


def parse_error_notebook_seed() -> list[dict[str, str]]:
    fp = BASE_DIR / "Cadernos_FGV" / "00_BCB_Caderno_de_Erros_FGV.md"
    if not fp.exists():
        return []
    entries: list[dict[str, str]] = []
    for line in fp.read_text(encoding="utf-8").splitlines():
        if not line.strip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) >= 7 and cells[0] not in ("Data", ":---", "*Exemplo*", ""):
            entries.append({
                "created_at": cells[0],
                "discipline": cells[1],
                "topic": cells[2],
                "error_type": cells[3],
                "mistake": cells[4],
                "golden_rule": cells[5],
                "reviewed": 1 if "x" in cells[6].lower() else 0,
            })
    return entries


def sync_errors_to_markdown(rows: list[dict[str, Any]]) -> None:
    fp = BASE_DIR / "Cadernos_FGV" / "00_BCB_Caderno_de_Erros_FGV.md"
    header = (
        "# Caderno 00 — `00_BCB_Caderno_de_Erros_FGV`\n"
        "## Registro Estratégico de Erros e Revisão Ativa (Sábados)\n"
        "**Concurso:** Auditor do Banco Central do Brasil (Edital nº 01/2026) — Perfil 3: Inteligência de Dados  \n"
        "**Regra de uso:** Toda questão errada ou acertada \"no chute\" em qualquer um dos 12 cadernos entra aqui. Revise este arquivo todos os sábados antes do simulado.\n\n"
        "---\n\n"
        "## Como classificar cada erro\n"
        "- **Conceito:** Não sabia a teoria, fórmula ou artigo de lei.\n"
        "- **Pegadinha FGV:** Sabia o assunto, mas caiu em inversão semântica, exceção ou detalhe do enunciado.\n"
        "- **Desatenção / Tempo:** Erro de leitura rápida, conta ou troca de gabarito.\n\n"
        "---\n\n"
        "## Tabela de Registro de Erros\n\n"
        "| Data | Caderno / Disciplina | Tópico do Edital | Tipo de Erro | O que eu errei / Pegadinha FGV | Regra de Ouro para Nunca Mais Errar | Revisado? |\n"
        "| :--- | :--- | :--- | :--- | :--- | :--- | :---: |\n"
        "| *Exemplo* | *08 — Estatística* | *p-valor* | *Pegadinha FGV* | *Marquei que p-valor é P(H0\\|dados)* | *p-valor = P(dados extremos \\| H0 verdadeira)* | [ ] |\n"
    )
    lines = [header]
    for r in rows:
        esc = lambda s: str(s or "").replace("|", "\\|").replace("\n", " ")
        chk = "[x]" if r.get("reviewed") else "[ ]"
        lines.append(
            f"| {esc(r.get('created_at'))} | {esc(r.get('discipline'))} | {esc(r.get('topic'))} | "
            f"{esc(r.get('error_type'))} | {esc(r.get('mistake'))} | {esc(r.get('golden_rule'))} | {chk} |\n"
        )
    fp.write_text("".join(lines), encoding="utf-8")
