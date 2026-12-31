# Guia Teórico 08 — E7: Qualidade, Governança, Privacidade, Segurança e IA Responsável
**Peso na Prova:** 6 questões (6,7% da Objetiva) + Altíssima incidência transversal na Discursiva  
**Tópicos Cobertos:** E7.01 a E7.06 do Edital Verticalizado

---

## 1. Qualidade de Dados — As 8 Dimensões do Edital (E7.01)

Memorize cada uma das **8 dimensões** listadas textualmente no Edital Anexo I:

| Dimensão | O que Verifica na Prática | Exemplo de Falha em Prova |
| :--- | :--- | :--- |
| **1. Exatidão / Acurácia** | Grau em que o dado reflete corretamente o objeto no mundo real | Saldo registrado como R$ 10 mil quando o real no extrato é R$ 100 mil |
| **2. Completude** | Presença de todos os registros e campos obrigatórios esperados | 12% dos cadastros sem campo obrigatório `CNPJ` |
| **3. Consistência** | Ausência de contradição entre sistemas, tabelas ou regras internas | Saldo contábil no DW diverge do sistema contábil primário |
| **4. Validade** | Conformidade com formato, tipo, faixa ou domínio permitido | Data `31/02/2026`, UF `"XX"` ou taxa de juros negativa impossível |
| **5. Unicidade** | Ausência de registros duplicados para a mesma entidade real | Mesmo CPF/CNPJ cadastrado com 2 IDs diferentes |
| **6. Integridade** | Preservação de relacionamentos e integridade referencial | Operação de crédito apontando para `id_banco` inexistente |
| **7. Atualidade (*Currency*)** | Grau em que os dados estão atualizados em relação ao momento atual | Endereço ou segmento prudencial de banco desatualizado há 2 anos |
| **8. Tempestividade (*Timeliness*)** | Disponibilidade do dado no momento exigido pela decisão/SLA | Balancete diário só chega 3 dias após o fechamento regulatório |

- **Ciclo Operacional de Qualidade:** *Perfilamento* (*Data Profiling* — estatísticas exploratórias de nulos, cardinalidade, padrões) → *Definição de Regras e Indicadores (DQIs)* → *Limpeza, Padronização, Enriquecimento e Reconciliação* → *Análise de Causa-Raiz* (corrigir na origem, não só mascarar no BI!) → *Gestão de Incidentes e Trilhas de Auditoria*.
- **Qualidade aplicada a ML/IA:** rótulos ruidosos (*label noise*), viés de amostragem, *data drift* e contaminação de documentos em RAG degradam o modelo (*"Garbage In, Garbage Out"*).

---

## 2. Governança de Dados, DAMA-DMBOK e Governança de Modelos (E7.02–E7.03)

### 2.1 Papéis de Governança (DAMA-DMBOK — Clássico FGV!)
- **Data Owner (Proprietário dos Dados):** executivo/gestor de negócio com **autoridade decisória** e responsabilidade (*accountability*) pelo domínio (aprova classificação, regras de acesso, definição oficial e políticas de compartilhamento).
- **Data Steward (Curador / Gestor Operacional):** atua no dia a dia garantindo **qualidade**, definição de termos no glossário, metadados, resolução de problemas e cumprimento das políticas do *Owner*.
- **Data Custodian (Custodiante — TI/Engenharia):** responsável pela **guarda técnica** — infraestrutura, bancos, pipelines, backups, criptografia e aplicação prática dos controles de acesso aprovados.
- **Usuário / Consumidor:** utiliza os dados em conformidade com os termos de uso e políticas de sigilo.

### 2.2 Governança de Metadados, MDM e Produtos de Dados
- **DAMA-DMBOK:** roda da gestão de dados (11 áreas de conhecimento com Governança de Dados no centro conectando Arquitetura, Modelagem, Armazenamento, Segurança, Integração, Documentos, MDM, DW/BI, Metadados e Qualidade).
- **MDM (*Master Data Management*):** cria a *Golden Record* (visão única confiável de entidades centrais como Instituições Financeiras) evitando duplicidades entre departamentos.
- **Produtos de Dados (*Data Products*):** conjuntos de dados tratados com contrato de esquema, SLA, documentação, linhagem, controle de acesso e métricas de qualidade claros para consumo seguro.

### 2.3 Governança e Risco de Modelos Analíticos e de IA (E7.03)
- Inspirado em boas práticas como **SR 11-7** (Fed) e **NIST AI RMF**:
  1. **Inventário central** e **classificação de risco/criticidade** (*tiering* por impacto financeiro/regulatório/cidadão).
  2. **Documentação completa** (premissas, dados de treino, limitações, *Model Cards* / *Datasheets*).
  3. **Validação Independente** (realizada por equipe **distinta** da que desenvolveu o modelo — avalia solidez conceitual, qualidade dos dados e testes de resultados/*backtesting*).
  4. **Monitoramento contínuo, auditoria e plano de contingência/*fallback*** em caso de degradação (*drift*).

---

## 3. Privacidade e LGPD — Lei nº 13.709/2018 (E7.04)

- **Escopo e Conceitos-Chave:**
  - *Dado Pessoal:* informação relacionada a pessoa natural identificada ou identificável.
  - *Dado Pessoal Sensível:* origem racial/étnica, convicção religiosa, opinião política, filiação sindical, saúde/vida sexual, dado genético/biométrico (exige bases legais mais restritas do art. 11!).
  - **Pegadinha Máxima (Arts. 12 e 13, § 4º):** **Anonimização** (irreversível com meios técnicos razoáveis → **não** é dado pessoal, **sai** da LGPD, salvo se usada para perfilamento comportamental). **Pseudonimização** (substitui identificador direto mantendo tabela/chave separada → **é reversível, CONTINUA sendo dado pessoal sujeito integralmente à LGPD!**).
- **10 Princípios (Art. 6º — destaque aos cobrados):** **Finalidade** (propósito legítimo específico), **Adequação** (compatibilidade), **Necessidade / Minimização** (limitação ao mínimo necessário), Livre Acesso, Qualidade, **Transparência**, **Segurança**, **Prevenção**, **Não Discriminação** e **Responsabilização e Prestação de Contas**.
- **Bases Legais (Art. 7º) e Setor Público (Arts. 23–30):**
  - Órgãos públicos tratam dados **sem exigir consentimento** com base em **cumprimento de obrigação legal ou regulatória** e **execução de políticas públicas** previstas em leis/regulamentos/convênios, devendo dar publicidade às hipóteses (art. 23), indicar **Encarregado (DPO)** e manter **ROPA** (*Registro das Operações de Tratamento* — art. 37).
- **Agentes de Tratamento:** **Controlador** (toma decisões sobre finalidade e meios) vs. **Operador** (realiza tratamento em nome e sob ordens do Controlador). **Encarregado (DPO)** faz a ponte Controlador ↔ Titulares ↔ **ANPD**.
- **Direitos dos Titulares (Arts. 18 e 20):** confirmação, acesso, correção, eliminação (quando baseado em consentimento/excessivo), portabilidade, informação sobre compartilhamento e **Art. 20: revisão de decisões tomadas unicamente com base em tratamento automatizado** + explicação dos critérios!
- **Incidentes (Art. 48):** Controlador deve comunicar à **ANPD** e ao **titular** em prazo razoável quando o incidente puder acarretar **risco ou dano relevante**.
- **Privacy by Design e by Default (Art. 46, § 2º):** privacidade embutida na arquitetura desde a concepção e configurações padrão mais restritivas; uso de **mascaramento** e **dados sintéticos** em ambientes de teste/homologação e modelos!

---

## 4. Segurança da Informação, IAM, Zero Trust e ISO 27001/27002 (E7.05)

- **5 Pilares CIDAN:**
  - **C**onfidencialidade (só autorizados acessam — garantida por **criptografia** e controle de acesso);
  - **I**ntegridade (dado não alterado indevidamente — hash/MAC/assinatura);
  - **D**isponibilidade (acessível quando necessário — redundância, backup, anti-DDoS);
  - **A**utenticidade (garantia da identidade de quem emitiu);
  - **N**ão Repúdio / Irretratabilidade (autor não pode negar autoria — garantido por **assinatura digital assimétrica** ICP-Brasil). *(Pegadinha: assinatura digital garante A, I e N — **não** garante Confidencialidade!)*.
- **Criptografia e Gestão de Chaves/Segredos:**
  - *Simétrica (AES-256):* mesma chave cifra e decifra (rápida — para volumes em repouso/dados).
  - *Assimétrica (RSA / ECC):* par chave pública/privada (troca de chaves, assinatura digital).
  - *Hash (SHA-256):* unidirecional/irreversível (verificação de integridade e armazenamento seguro de senhas com *salt* e *Argon2/bcrypt*).
  - *Em trânsito (TLS 1.3)* vs. *Em repouso (TDE/KMS/HSM)*. Segredos/API Keys **nunca** em código no Git → usar *Secrets Manager / Vault* com rotação.
- **Backups e Continuidade:** regra **3-2-1** (3 cópias, 2 mídias distintas, 1 *off-site*/imutável contra ransomware); **RPO** (perda máxima tolerável de dados no tempo) vs. **RTO** (tempo máximo tolerável de parada para restauração); plano de resposta a incidentes (Preparação → Detecção/Análise → Contenção/Erradicação/Recuperação → Lições Aprendidas).
- **IAM e Controle de Acesso:**
  - **RBAC (*Role-Based*):** permissões por papel/cargo.
  - **ABAC (*Attribute-Based*):** avalia dinamicamente atributos do usuário, dado (classificação sigilosa), ação e contexto (horário, dispositivo, rede).
  - **Privilégio Mínimo** + **Segregação de Funções** (quem desenvolve não aprova nem implanta sozinho em produção).
- **Zero Trust (NIST SP 800-207):** *"Nunca confie, sempre verifique"* — elimina perímetro confiável implícito na rede interna; verificação explícita contínua, acesso de menor privilégio e assunção de violação (*assume breach* — microsegmentação).
- **Segurança de APIs, Pipelines, Nuvem e Cadeia de Suprimentos:** OAuth 2.0/OIDC, mTLS, *rate limiting*, varredura de dependências/SBOM (*Software Bill of Materials*), imagens Docker assinadas e SAST/DAST.
- **ISO/IEC 27001 vs. 27002:** **27001** define os **requisitos certificáveis** do SGSI (*Sistema de Gestão de Segurança da Informação*); **27002** fornece o **guia detalhado de boas práticas/controles** (na revisão 2022: 93 controles em 4 temas: Organizacionais, Pessoas, Físicos e Tecnológicos).

---

## 5. Ética e IA Responsável (E7.06)
- **Princípios Centrais:** Justiça/Equidade (*Fairness*), Não Discriminação, Transparência, Explicabilidade, Robustez/Segurança, Privacidade, **Supervisão Humana (*Human-in-the-loop*)** e **Prestação de Contas (*Accountability*)**.
- **Viés Algorítmico e Discriminação por *Proxy*:** remover explicitamente atributos protegidos (*fairness through unawareness*) **NÃO** garante equidade, pois outras variáveis (CEP, renda, escola) atuam como *proxies*! Medir métricas de equidade por subgrupos (*Demographic Parity, Equalized Odds, Equal Opportunity*).
- **Avaliação de Impacto Algorítmico (AIA):** análise sistemática prévia e periódica de riscos a direitos fundamentais, vieses, opacidade, limites da automação e medidas mitigadoras durante todo o ciclo de vida da IA.
