# Caderno 11 — `11_BCB_E7_Governanca_LGPD_Seguranca`
## Módulo II (E7): Qualidade, Governança, Privacidade, Segurança, Ética e IA Responsável (6 questões na prova | Meta: 15q/semana)
**Filtro de referência:** Banca FGV | 2022–2026 | Nível Superior (TCU, CGU, CVM, STN, ANPD, Tribunais, SEFAZ)  
**Formato:** 10 Questões Objetivas inéditas estilo FGV + 1 Questão Discursiva (até 30 linhas / 20 pontos)  
**Instrução:** Resolva todas antes de consultar o gabarito comentado ao final.

---

## Parte I — Questões Objetivas

### Questão 01 (Dimensões da Qualidade de Dados)
Ao auditar uma base cadastral de instituições financeiras, verificou-se que: (i) 12% dos registros estavam sem o campo obrigatório `CNPJ`; (ii) o mesmo CNPJ aparecia cadastrado duas vezes com códigos internos diferentes; e (iii) o saldo contábil na tabela analítica divergia do saldo oficial no sistema contábil primário.

Essas três falhas violam, respectivamente, as dimensões de qualidade de dados denominadas:

A) tempestividade, validade e atualidade.  
B) acurácia, não repúdio e autenticidade.  
C) integridade referencial, confidencialidade e disponibilidade.  
D) linhagem, pseudonimização e anonimização.  
E) **completude**, **unicidade** e **consistência** (ou exatidão/integridade entre fontes).
---

### Questão 02 (Governança de Dados e DAMA-DMBOK — Papéis)
No modelo operacional de governança de dados baseado no **DAMA-DMBOK**, a distinção correta entre **Data Owner (Proprietário dos Dados)**, **Data Steward (Curador/Gestor Operacional dos Dados)** e **Data Custodian (Custodiante)** é:

A) o *Data Custodian* define regras de negócio e aprova políticas estratégicas; o *Data Owner* configura backups físicos no banco.  
B) o **Data Owner** tem responsabilidade executiva/decisória sobre os dados de seu domínio (classificação, acesso e prestação de contas); o **Data Steward** operacionaliza a qualidade, definições do glossário, metadados e conformidade no dia a dia; e o **Data Custodian** (TI) garante a guarda técnica, segurança, armazenamento, backup e disponibilidade da infraestrutura.  
C) o DAMA-DMBOK trata exclusivamente de segurança cibernética de redes, sem cobrir qualidade ou metadados.  
D) todos os três papéis devem ser concentrados na mesma pessoa física para agilizar decisões.  
E) o *Data Steward* substitui a figura do Encarregado (DPO) prevista na LGPD.
---

### Questão 03 (LGPD — Princípios e Bases Legais)
Nos termos da **Lei nº 13.709/2018 (LGPD)**, um órgão público federal que trata dados pessoais estritamente indispensáveis para o exercício de suas competências regulatórias e de supervisão previstas em lei:

A) fica dispensado de indicar Encarregado pelo Tratamento de Dados Pessoais (DPO) e de manter registro das operações de tratamento.  
B) depende obrigatoriamente do consentimento individual expresso de cada cidadão para realizar qualquer fiscalização legal.  
C) pode fundamentar o tratamento em bases legais distintas do consentimento (como cumprimento de obrigação legal ou regulatória e execução de políticas públicas previstas em leis e regulamentos), devendo ainda observar princípios como finalidade, adequação, necessidade (minimização), transparência e segurança.  
D) está integralmente isento de cumprir a LGPD por pertencer à Administração Pública.  
E) pode compartilhar dados pessoais irrestritamente com empresas privadas para fins comerciais sem respaldo legal.
---

### Questão 04 (LGPD — Anonimização vs. Pseudonimização)
Uma equipe deseja disponibilizar microdados de reclamações bancárias para pesquisa acadêmica. Para proteger os titulares, substituiu o CPF por um código interno vinculado a uma tabela de correspondência mantida em cofre separado na instituição.

De acordo com a LGPD (arts. 12 e 13), essa técnica caracteriza:

A) violação automática da LGPD, sendo a pseudonimização proibida no setor público.  
B) criptografia assimétrica com chave pública aberta.  
C) eliminação definitiva dos dados pessoais.  
D) **pseudonimização**, pois os dados ainda podem ser associados direta ou indiretamente a um indivíduo mediante o uso de informação adicional mantida separadamente pelo controlador — continuando, portanto, sujeitos à LGPD.  
E) **anonimização irreversível**, razão pela qual os dados deixam integralmente de ser considerados dados pessoais sob a LGPD.
---

### Questão 05 (LGPD — Agentes de Tratamento e Incidentes de Segurança)
Em um contrato de nuvem no qual o Banco Central define as finalidades e decisões essenciais sobre o tratamento de dados pessoais e uma empresa contratada apenas executa o armazenamento e processamento seguindo estritamente as instruções da autarquia, o BCB e a empresa atuam, respectivamente, como:

A) Encarregado (DPO) e Titular.  
B) Operador e Controlador.  
C) **Controlador** e **Operador**; ocorrendo incidente de segurança que possa acarretar risco ou dano relevante aos titulares, o Controlador deverá comunicar à **ANPD** e ao **titular** em prazo razoável.  
D) ANPD e Controlador Conjunto exclusivamente.  
E) Custodiante e Subcontrolador isento de responsabilidade.
---

### Questão 06 (Segurança da Informação — Propriedades e Criptografia)
Um documento regulatório assinado digitalmente com certificado ICP-Brasil por um diretor do BCB garante ao destinatário que o conteúdo não foi alterado em trânsito e que o remetente não poderá negar posteriormente sua autoria.

Essas duas propriedades de segurança da informação correspondem, respectivamente, a:

A) resiliência e mascaramento.  
B) confidencialidade e disponibilidade.  
C) disponibilidade e anonimização.  
D) **integridade** e **não repúdio** (além de autenticidade).  
E) confidencialidade e segregação de funções.
---

### Questão 07 (Controle de Acesso — RBAC, ABAC, Privilégio Mínimo e Zero Trust)
Ao modernizar o controle de acesso a uma plataforma analítica com dados sigilosos, o arquiteto adota **ABAC**, **privilégio mínimo**, **segregação de funções** e arquitetura **Zero Trust**.

Assinale a afirmação correta sobre esses conceitos:

A) No **RBAC**, permissões são atribuídas a papéis/funções; no **ABAC**, decisões de acesso avaliam dinamicamente atributos (do usuário, do recurso, da ação e do contexto, como classificação do dado e horário); o **privilégio mínimo** concede apenas o acesso estritamente necessário; e o **Zero Trust** adota verificação explícita contínua ("nunca confie, sempre verifique").  
B) Zero Trust elimina a necessidade de criptografia em trânsito (TLS) dentro da rede interna.  
C) ABAC impede o uso de autenticação multifator (MFA).  
D) No modelo **Zero Trust**, qualquer usuário ou serviço já autenticado dentro da rede interna corporativa passa a receber confiança implícita irrestrita.  
E) Segregação de funções significa atribuir ao mesmo servidor a permissão de desenvolver, aprovar, implantar e auditar alterações em produção.
---

### Questão 08 (Normas ISO/IEC 27001 e 27002)
Acerca da relação entre as normas internacionais **ISO/IEC 27001** e **ISO/IEC 27002**:

A) a ISO/IEC 27002 define especificamente a sintaxe da linguagem SQL.  
B) a **ISO/IEC 27001** estabelece os requisitos para implementar, manter e melhorar continuamente um Sistema de Gestão de Segurança da Informação (SGSI) — sendo passível de certificação —, enquanto a **ISO/IEC 27002** fornece diretrizes e boas práticas detalhadas para seleção e implementação de controles de segurança (organizacionais, pessoas, físicos e tecnológicos).  
C) ambas aplicam-se exclusivamente à proteção de dados pessoais, substituindo a LGPD no Brasil.  
D) a ISO/IEC 27001 proíbe a gestão de riscos baseada em contexto organizacional.  
E) a ISO/IEC 27002 é a norma certificável que estabelece requisitos obrigatórios do SGSI; a ISO/IEC 27001 é apenas um catálogo facultativo de controles.
---

### Questão 09 (Governança de Modelos Analíticos e Risco de Modelo)
Na gestão de **risco de modelos analíticos e de IA** em instituições financeiras e reguladores, a prática essencial de segunda/terceira linha de defesa para mitigar decisões baseadas em modelos defeituosos ou defasados é:

A) manter inventário formal de modelos, classificação por criticidade/risco, documentação técnica completa, **validação independente** (conceitual, de dados e de resultados), monitoramento contínuo em produção e plano de contingência/*fallback*.  
B) permitir que o próprio desenvolvedor do modelo seja o único validador independente antes da entrada em produção.  
C) dispensar documentação técnica para modelos de caixa-preta (*deep learning*).  
D) terceirizar integralmente a responsabilidade regulatória para o fornecedor de nuvem.  
E) congelar todos os modelos sem revisão periódica por pelo menos 10 anos.
---

### Questão 10 (Ética, IA Responsável e Avaliação de Impacto Algorítmico)
Uma instituição financeira utiliza um algoritmo automatizado para negar crédito a pequenos empreendedores. Embora o modelo não inclua a variável "raça" ou "gênero" explicitamente, utiliza CEP e histórico escolar que atuam como *proxies* fortemente correlacionados, gerando taxas de aprovação sistematicamente inferiores para grupos protegidos.

Esse fenômeno e a medida adequada de IA responsável correspondem a:

A) erro de sintaxe no pipeline de ETL.  
B) ausência total de discriminação, pois a simples remoção explícita do atributo sensível (*fairness through unawareness*) garante equidade matemática.  
C) conformidade automática com a LGPD, dispensando direito à explicação ou revisão de decisões automatizadas (art. 20 da LGPD).  
D) privacidade diferencial; aumentar o tamanho do conjunto de treinamento sem auditar subgrupos.  
E) **viés indireto (discriminação por *proxy*)**; conduzir **avaliação de impacto algorítmico**, testar métricas de equidade (*fairness*) por subgrupos, mitigar variáveis *proxy* enviesadas, assegurar explicabilidade, revisão humana e prestação de contas.
---

## Parte II — Questão Discursiva (Até 30 linhas | 20 pontos)

**Enunciado:**  
Um novo programa analítico do BCB integrará bases internas sigilosas com dados cadastrais de pessoas físicas para construir modelos preditivos de risco e disponibilizar ambientes de teste para cientistas de dados.  

Como Auditor de Inteligência de Dados, redija um parecer técnico contemplando:
1. **Governança e qualidade de dados (7 pontos):** defina papéis do DAMA-DMBOK (*Data Owner*, *Data Steward* e Custodiante), dimensões prioritárias de qualidade e controles de linhagem/auditoria.
2. **Privacidade (LGPD) e ambientes de teste (7 pontos):** explique a aplicação de *Privacy by Design*, minimização, bases legais aplicáveis ao poder público e a diferença prática entre **anonimização**, **pseudonimização** e **mascaramento** para proteger ambientes analíticos e de homologação/teste.
3. **Segurança e IA responsável (6 pontos):** indique controles de acesso (RBAC/ABAC, privilégio mínimo e Zero Trust) alinhados à ISO/IEC 27001/27002 e medidas de governança/avaliação de impacto algorítmico para uso ético dos modelos.

---

## Parte III — Gabarito Comentado e Espelho da Discursiva

| Questão | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Resposta** | **E** | **B** | **C** | **D** | **C** | **D** | **A** | **B** | **A** | **E** |

- **01 — E:** Campo obrigatório vazio = completude; registro duplicado = unicidade; divergência entre sistemas = consistência.
- **02 — B:** Divisão clássica DAMA-DMBOK: Owner (decisão/responsabilidade), Steward (qualidade/metadados operacionais), Custodian (infraestrutura/segurança técnica).
- **03 — C:** Órgão público atua por obrigação legal/regulatória e políticas públicas (art. 7º e art. 23 da LGPD), sempre respeitando os princípios do art. 6º.
- **04 — D:** Tabela de correspondência mantida separadamente = pseudonimização (art. 13, § 4º da LGPD) → **continua sendo dado pessoal**! Pegadinha muito frequente da FGV.
- **05 — C:** Controlador decide; Operador executa sob ordens. Incidente com risco/dano relevante exige comunicação do Controlador à ANPD e ao titular (art. 48 da LGPD).
- **06 — D:** Assinatura digital garante autenticidade, integridade e não repúdio (não garante confidencialidade — esta vem da criptografia do conteúdo).
- **07 — A:** Distinção precisa entre RBAC, ABAC, privilégio mínimo e Zero Trust.
- **08 — B:** 27001 = requisitos certificáveis do SGSI; 27002 = guia de controles.
- **09 — A:** Validação independente, inventário, documentação, monitoramento e contingência formam o núcleo de gestão de risco de modelos.
- **10 — E:** Remover apenas o atributo sensível (*fairness through unawareness*) não elimina discriminação por *proxy*; exige avaliação de impacto algorítmico, testes de equidade e revisão humana (art. 20 da LGPD).

### Espelho da Discursiva (20 pontos)
- **Item 1 (7 pts):** Papéis claros (*Owner*, *Steward*, *Custodian*) (3 pts); dimensões de qualidade (completude, acurácia, consistência, unicidade, tempestividade) + catálogo/linhagem e trilhas de auditoria (4 pts).
- **Item 2 (7 pts):** *Privacy by Design*, minimização/necessidade e bases legais do setor público (obrigação legal/políticas públicas) (3 pts); diferenciação correta entre anonimização (irreversível, fora da LGPD), pseudonimização (reversível com chave separada, dentro da LGPD) e mascaramento/dados sintéticos para ambientes de teste/homologação (4 pts).
- **Item 3 (6 pts):** Controles de acesso (RBAC/ABAC, privilégio mínimo, segregação de funções, Zero Trust, criptografia em trânsito/repouso e controles ISO 27001/27002) (3,5 pts); avaliação de impacto algorítmico, testes de equidade/vieses, explicabilidade e supervisão humana (2,5 pts).
