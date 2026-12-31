# Guia Teórico 09 — E8: Inteligência de Decisão, Setor Público e Contexto Institucional
**Peso na Prova:** 6 questões (6,7% da Objetiva) + Contextualização Estratégica para Discursiva  
**Tópicos Cobertos:** E8.01 a E8.05 do Edital Verticalizado

---

## 1. Estruturação de Problemas, Cenários, Multicritério e PO (E8.01–E8.02)

### 1.1 Estruturação e Tradução Analítica
- **Decomposição MECE:** *Mutuamente Exclusiva e Coletivamente Exaustiva* (árvores lógicas / *issue trees*) — evita sobreposição e lacunas ao quebrar um problema complexo de supervisão em perguntas analíticas testáveis.
- Explicitar **hipóteses** (testáveis), **premissas** (condições assumidas), **restrições** (orçamento, prazo, LGPD, sigilo bancário) e **incertezas**.

### 1.2 Análise de Cenários, Sensibilidade e Multicritério (MCDA)
- **Análise de Cenários:** constrói futuros plausíveis coerentes (base, estresse severo, otimista) combinando choques macroeconômicos correlacionados.
- **Análise de Sensibilidade:** varia um ou poucos parâmetros por vez (ex.: peso de critério ou taxa de desconto) para verificar quão robusto é o ranking ou resultado.
- **Análise de Decisão Multicritério (MCDA):** estrutura trade-offs entre critérios conflitantes em unidades distintas (custo R$, impacto sistêmico, risco LGPD, prazo):
  - *Soma Ponderada Normalizada (WSM)*;
  - **AHP (*Analytic Hierarchy Process* — Saaty):** comparações pareadas em escala 1–9 gerando pesos + verificação de **Razão de Consistência ($RC < 0{,}10$)**;
  - *TOPSIS:* escolhe alternativa mais próxima da solução ideal positiva e mais distante da anti-ideal.

### 1.3 Pesquisa Operacional (PO), Otimização, Simulação e Decisão sob Incerteza
- **Taxonomia Analítica:** **Descritiva** (*o que aconteceu?*) → **Diagnóstica** (*por que aconteceu?*) → **Preditiva** (*o que tende a acontecer?*) → **Prescritiva** (*o que devemos fazer? — otimização/simulação*).
- **Programação Linear (PL):** maximizar/minimizar função objetivo linear $Z = c^Tx$ sujeita a restrições lineares $Ax \le b$, $x \ge 0$.
  - **Teorema Fundamental da PL:** se houver solução ótima finita em região viável não vazia, pelo menos uma solução ótima está em um **vértice (ponto extremo)** da região viável.
  - **Simplex:** caminha de vértice em vértice melhorando $Z$.
  - **Análise de Sensibilidade / Dualidade:** **Preço-sombra (valor dual)** mede quanto $Z$ melhora ao relaxar em 1 unidade o recurso de uma restrição **ativa (sem folga)**. Restrição **inativa (com folga positiva)** tem **preço-sombra = ZERO**! *(Pegadinha clássica FGV!)*.
  - *Programação Inteira / Mista (MILP):* quando variáveis representam decisões indivisíveis (`0/1` alocar auditor ou não).
- **Simulação de Monte Carlo:** gera milhares de amostras aleatórias respeitando distribuições e correlações dos fatores de risco, obtendo a **distribuição completa dos resultados** (quantis extremos, VaR, probabilidades de ruptura — supera a "falácia da média").
- **Critérios de Decisão sob Incerteza (sem probabilidades conhecidas) vs. Risco (com probabilidades):**
  - *Com probabilidades (Risco):* **Valor Monetário Esperado (VME)** = $\sum p_i V_i$ + **Árvores de Decisão**.
  - *Sem probabilidades (Incerteza pura):* **Maximin (Wald)** (pessimista: maximiza o pior resultado possível); **Maximax** (otimista); **Hurwicz** ($\alpha \max + (1-\alpha)\min$); **Minimax Regret (Savage)** (minimiza o arrependimento máximo).

---

## 2. Avaliação de Impacto e Administração Pública (E8.02–E8.03)
- **Priorização de Casos de Uso:** equilibrar valor público, maturidade/disponibilidade de dados, esforço/custo, risco regulatório/ético e critérios mensuráveis de sucesso (*ex ante*). Documentar **por que** uma iniciativa foi priorizada e suas limitações.
- **Princípios da Adm. Pública & Governo Digital (Lei nº 14.129/2021):**
  - Foco no cidadão, desburocratização, interoperabilidade, **dados abertos por padrão** (respeitados sigilos legais e LGPD), **transparência ativa** (divulgação proativa sem esperar pedido — LAI, Lei nº 12.527/2011) vs. *transparência passiva*, e ***accountability*** (prestação de contas, justificativa baseada em evidências e responsabilização pelos resultados).
- **Gestão de Riscos no Setor Público (ISO 31000 / COSO ERM):**
  - **Risco Inerente** (nível sem controles) vs. **Risco Residual** (após controles aplicados).
  - **4 Respostas ao Risco:** *Evitar* (não realizar a atividade), *Mitigar/Reduzir* (controles para baixar probabilidade/impacto), *Transferir/Compartilhar* (seguro/terceirização com responsabilidade clara) ou *Aceitar/Tolerar* (dentro do apetite a risco).
- **Ciclo e Avaliação de Políticas Públicas:**
  1. Formação da Agenda → 2. Formulação → 3. Tomada de Decisão → 4. Implementação → 5. Avaliação.
  - **Avaliação *ex ante*:** diagnóstico de problema, análise de custo-benefício/impacto regulatório (AIR) antes de lançar.
  - **Monitoramento / Avaliação de Processo:** acompanha execução, insumos e entregas (**eficiência** e **eficácia**) em tempo real.
  - **Avaliação de Impacto (*ex post*):** verifica causalmente (DiD, RDD, RCT, Controle Sintético) se a política produziu o efeito líquido desejado (**efetividade**).

---

## 3. Dados e IA na Supervisão Financeira, Cultura e Gestão (E8.04–E8.05)

### 3.1 SupTech e Aplicações Institucionais no BCB
- **SupTech (*Supervisory Technology*):** uso de Big Data, ML, grafos, NLP e LLMs para tornar a supervisão do SFN e do SPB mais **preventiva, granular e baseada em risco**:
  - Detecção de fraudes/atipicidades em tempo real (Pix), prevenção à lavagem de dinheiro (grafos societários), alerta precoce de risco de liquidez/crédito, análise de reclamações de clientes (NLP) e sumarização de relatórios prudenciais (RAG com supervisão humana).
- **Cultura Orientada a Dados & Gestão da Mudança:**
  - Tecnologia sozinha não cria cultura (*data-driven*). Requer **patrocínio executivo**, **times multidisciplinares** (*squads* com supervisores, cientistas de dados, engenheiros, economistas e jurídico), alfabetização em dados (*data literacy*), e gestão da mudança estruturada (ex.: modelo **ADKAR** — *Awareness, Desire, Knowledge, Ability, Reinforcement*, ou 8 passos de **Kotter**) vencendo resistências culturais.
  - Princípio da **parcimônia técnica:** preferir o modelo mais simples e interpretável que resolva adequadamente o problema antes de adotar soluções opacas complexas.

### 3.2 Gestão de Projetos, Processos e Planejamento Estratégico (E8.05)
- **Gestão de Projetos (PMBOK / Ágil / Híbrida):**
  - *Preditiva (Cascata/Waterfall):* escopo fechado no início, marcos rígidos (obras, entregas regulatórias fixas).
  - *Ágil (**Scrum**: Sprints, Product Owner, Scrum Master, Daily, Review, Retrospectiva; **Kanban**: fluxo contínuo, visualização em quadro, limitação de **WIP** — *Work in Progress* — para reduzir gargalos e *lead time*):* ideal para produtos de dados/ML onde há alta incerteza exploratória.
  - **Abordagem Híbrida:** padrão mais aderente ao setor público/BCB — combina **governança preditiva de prazos/marcos regulatórios/riscos** com **execução iterativa ágil** em *sprints* com protótipos e entregas incrementais de valor.
- **Gerenciamento de Processos (BPM / BPMN):**
  - Mapeamento **AS-IS** (processo atual — identifica gargalos, retrabalho e pontos de falha) → Redesenho **TO-BE** (processo futuro otimizado — **nunca automatizar um processo ruim sem redesenhá-lo antes!**) → Modelagem **BPMN** (eventos de início/intermediário/fim, atividades, *gateways* exclusivo `X` / paralelo `+` / inclusivo `O`, piscinas *pools* e raias *lanes*).
- **Planejamento Estratégico e Monitoramento:**
  - Análise **SWOT** (Forças/Fraquezas internas vs. Oportunidades/Ameaças externas).
  - **Balanced Scorecard (BSC):** traduz estratégia em objetivos e indicadores em 4 perspectivas. *Atenção setor público:* no topo não está o lucro privado, mas a **missão institucional e o valor público entregue à sociedade** (sustentada por Processos Internos, Aprendizado/Crescimento e Orçamento/Recursos).
  - **OKRs (*Objectives and Key Results*):** objetivo qualitativo inspirador + resultados-chave quantitativos mensuráveis em ciclos curtos (trimestrais), promovendo alinhamento ágil e foco em impacto (não apenas tarefas!).
