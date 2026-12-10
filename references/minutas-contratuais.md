# Minutas contratuais e documentos públicos Sankhya — base para RFP

Fonte: https://sankhya.com.br/minutas (consultado em 09/12/2026). Documentos lidos:

| Documento | Versão | Link |
|---|---|---|
| Contrato de Licença de Uso de Software (Sankhya Om) | a partir de 01/05/2025 | /wp-content/uploads/2025/09/Contrato-de-licenca-de-uso-de-Software.pdf |
| Contrato de Prestação de Serviços de Software (implantação) | a partir de 17/07/2024 (última publicada) | /wp-content/uploads/2025/09/CONTRATO-DE-PRESTACAO-DE-SERVICOS-DE-SOFTWARE-.pdf |
| Requisitos de Integração do Gateway da Sankhya | 2025 | /wp-content/uploads/2025/09/Requisitos-de-Integracao-do-Gateway-da-Sankhya.pdf |
| Requisitos de HW e SW (ambiente **não SaaS**) | 2026 | https://sankhya.com.br/requisitos/ → Requisitos_de_HW_e_SW_NaoSaaS.pdf |
| Book Melhores Práticas | 10/11/2022 | índice em `melhores-praticas-book.md` |

Versões anteriores (antes de 17/07/2024, contrato Ambiente Cloud) estão em /minutas-2/ — não usar
em RFP nova.

**Não publicados** (o contrato remete a eles; pedir ao comercial/jurídico quando a RFP perguntar):
*Termo de Integrações e Soluções Complementares*, *Regras de Atendimento e Atualizações* (SLA de
suporte, prazos de atendimento), *Regras de Tratamento de Dados e Segurança da Informação* (LGPD,
backup, segurança). Os três podem ser alterados unilateralmente pela Sankhya (cl. 2ª, 4ª e 9ª).

Uso: `Grep` pelo tema (ex.: "disponibilidade", "rescisão", "API") — não ler inteiro. Citar a
cláusula na justificativa quando a RFP pedir garantia contratual.

---

## Mapa: pergunta típica de RFP → resposta com base contratual

| Tema da pergunta | O que os documentos garantem | Classe sugerida | Fonte |
|---|---|---|---|
| Disponibilidade / SLA de uptime | **99,7%** de disponibilidade de acesso, seg–sex 08h–18h e sáb 08h–14h (Brasília), exceto feriados nacionais. Fora dessa janela não há percentual garantido. Ambiente pode ser trocado sem aviso desde que mantida a disponibilidade. | P se a RFP pede 24x7 ou créditos; T se só pede % | Licença cl. 10ª |
| Penalidade / crédito por indisponibilidade | Contrato **não prevê** crédito/multa por SLA. Responsabilidade da Sankhya limitada a danos diretos comprovados, teto de **50% das últimas 12 mensalidades**; excluídos lucros cessantes, danos indiretos e morais. | P/N (não prometer crédito) | Licença 11.17–11.18 |
| Política de versões / suporte a versões antigas | Suporte e atualização cobrem a **última versão e, no máximo, a anterior**. Cada versão tem **validade técnica de 3 meses**; módulos/funcionalidades podem ser descontinuados respeitando esse prazo. Formato da versão p.sbc (ex.: 4.8b375). | T | Licença 1.3 |
| Descontinuação / obsolescência | Pode descontinuar módulo/funcionalidade respeitada a validade técnica de 3 meses da versão. | T (descrever a regra) | Licença 1.3 |
| Testes de atualização | Testes de implantação e de atualizações que dependam de ação do cliente são responsabilidade do cliente. | — | Licença 11.19 |
| Prazo / renovação | Vigência de **3 anos**, renovação automática por períodos iguais, sem limite de renovações. | T | Licença cl. 5ª |
| Reajuste | Anual pelo **IGP-M/FGV** positivo; se a CCT da categoria da Sankhya for maior, vale a CCT. Propostas adicionais seguem a data-base da primeira proposta (proporcional). Variação de tributos repassada automaticamente. | — (comercial) | Licença 3.4, 3.8 |
| Atraso de pagamento | Multa 2%, juros, correção, honorários 10%. Service Desk suspenso a partir do **5º dia**; demais obrigações a partir do **15º dia**; inadimplência > **60 dias** = rescisão automática. Mensalidade não depende do fim da implantação. | — | Licença 3.2–3.5 |
| Rescisão / saída do contrato | Por culpa/iniciativa da Sankhya: cliente usa a solução por **12 meses** após o aviso. Por culpa/iniciativa do cliente: acesso ao software cancelado; banco em nuvem disponibilizado mediante **pedido formal, por até 15 dias** após a formalização da rescisão; cliente paga as mensalidades restantes até o fim da vigência. Justa causa: notificação com **30 dias úteis** para sanar. | P (devolução de dados existe, prazo curto, formato = o próprio banco) | Licença cl. 6ª |
| Exportação de dados ao fim do contrato | Entrega do **banco de dados** (acesso por "outros aplicativos de mercado"); não há previsão de formato aberto (CSV etc.) nem de custo zero no contrato. | P | Licença 6.2.b |
| Propriedade intelectual do software | Sankhya é titular única; licença limitada, não exclusiva, revogável, onerosa, uso interno; vedado sublicenciar, copiar, modificar, criar obra derivada, engenharia reversa. | — | Licença 1.1, 1.5–1.6 |
| Código-fonte de customizações | Contratos públicos **não tratam** da titularidade/entrega do fonte de customizações. Personalizações exigem nova proposta e **não têm garantia nem atendimento** do contrato. | VALIDAR | Implantação cl. 7ª XII |
| Customizações de terceiros | Terceiros não credenciados ou soluções fora do padrão de integração = **perda da garantia** e possível rescisão; Sankhya não responde por processamento de soluções de terceiros. | — | Licença 11.5, 11.16 |
| Acesso direto ao banco (SaaS) | Disponibilidade garantida "restringindo, entretanto, o **acesso direto**". Integração só via API pelo Gateway: **registros inseridos direto no banco não são reconhecidos**. | SELECT: P · escrita: N | Licença cl. 10ª; Gateway |
| LGPD / segurança / tratamento de dados | Remete ao documento *Regras de Tratamento de Dados e Segurança da Informação* (não publicado na página). Partes mantêm medidas técnicas e organizacionais contra acesso não autorizado, perda, alteração. Sigilo recíproco. LGPD citada como lei regente. | T com base no DPA; detalhe técnico = VALIDAR | Licença cl. 9ª, 11.2, 11.9–11.10 |
| Confidencialidade | Licença: sigilo recíproco sobre informações não públicas. Implantação: sigilo **perpétuo**. | T | Licença 11.9; Implantação cl. 6ª |
| Senhas / administração de acesso | Cliente troca no 1º acesso todas as senhas (inclusive SUP/administrador e das bases produção/teste/treinamento) e define regras e alçadas dos usuários. | — | Licença 11.1; Implantação XVIII |
| Anticorrupção / ética / compliance | Declarações anticorrupção (Lei 12.846/13, Lei 8.429/92), código de conduta e **canal de ética** (contatoseguro.com.br/pt/sankhya), Comitê de Integridade. | T | Licença 11.25–11.30 |
| Foro / solução de conflitos | Mediação (Lei 13.140/15) obrigatória antes de arbitragem/ação; 1ª reunião em 15–60 dias; foro **Uberlândia/MG**. | — | Licença cl. 8ª |
| Escopo funcional garantido | Funcionalidades nativas = as demonstradas na apresentação técnica da proposta, e só elas. | — | Licença 1.2, 11.15 |

## Implantação (Contrato de Prestação de Serviços de Software)

- Objeto: apoio na implantação e pós-implantação pela **Metodologia de Implantação de Sistemas
  Sankhya** — instalação, configuração/parametrização, configuração do banco e treinamentos
  teóricos e práticos (presencial ou EAD, conforme proposta) pela **Universidade Sankhya**.
- Cliente nomeia **usuário-chave** (conhece processos, nível usuário em TI/banco, autonomia para
  decidir e assinar OS); capacitação ("Gestão da Capacitação") em **até 4 meses**; substituição em
  até 15 dias se ele sair (prazo soma às horas).
- **Matriz de responsabilidades** anexa à proposta; atraso do cliente soma horas a seu custo.
  Serviços fora da proposta = horas **complementares** pela tabela vigente.
- Cancelamento de agenda com menos de **48 h**: multa equivalente a **8 h**.
- Toda prestação registrada em **ordem de serviço**.
- Término: **homologação** dos processos do escopo inicial; depois segue o *Acompanhamento
  Evolutivo* enquanto vigorar a licença.
- Denúncia imotivada com **60 dias** de aviso (sem aviso: multa de 20% dos serviços).
- Pode ser executada por **terceiro credenciado** pela Sankhya (canais/franquias), sob
  responsabilidade da contratada.
- Despesas de viagem por conta do cliente (aéreo acima de 300 km; hotel mínimo 3 estrelas;
  horas de deslocamento cobradas).
- Não aliciamento de profissionais por **12 meses** (multa R$ 50.000, INPC).
- Mão de obra terceirizada contratada pelo cliente = perda da garantia do software.

## Integração — API Gateway (EIP)

- Modelo oficial: **toda integração via API**, passando pelo Gateway; gravação direta no banco não
  é reconhecida.
- Cliente: EIP (Sankhya Om) **4.16 ou superior**; EIP acessível externamente (liberar IPs do
  Gateway se houver restrição); cadastrar ambiente de integração e gerar **token por ambiente**;
  certificado SSL válido se HTTPS; usuário com acesso às rotinas usadas.
- Integrador: **AppKey** emitida pela Sankhya + **Sankhya ID** + token do ambiente do cliente.
- **Limites técnicos:** rate limit de **1.000 requisições por minuto por cliente**; **timeout de 1
  minuto** por requisição; **paginação obrigatória** (`offsetPage`).
- Links úteis citados: credenciamento Sankhya ID, documentação da API, liberação de ambientes,
  mapeamento de serviços, **página de status do Gateway**, comunidade.
- Cobrança por volume de chamadas: **não consta** dos documentos → remeter à proposta comercial.

## Infraestrutura em ambiente NÃO SaaS (on-premises / nuvem própria)

Usar só quando a RFP perguntar de on-premises ou nuvem privada. No SaaS a infraestrutura é da Sankhya.

| Perfil | Produção BD (OLTP) vCPU/RAM GB/Disco GB | Aplicação (até 150 usuários) | Testes BD | SGBD |
|---|---|---|---|---|
| A Small | 4 / 8 / 100 | 4 / 8 / 100 | 4 / 8 / 100 | Oracle/SQL Server XE/Express |
| B Medium | 10 / 64 / 200 | 8 / 24 / 100 | 6 / 32 / 200 | Standard |
| C Large | 24 / 128 / 300 (+ OLAP 8/64/200) | 12 / 32 / 100 (×2) + Job 8/24 + API 8/24 + eSocial 6/8 | 10 / 64 / 300 | Standard |
| D Extra Large | 32 / 256 / 400 (+ OLAP 16/128/300) | 16 / 64 / 100 (×2) + Jobs + API 12/32 + eSocial 8/16 | 12 / 128 / 400 | Enterprise |
| E Enterprise | sob demanda, dimensionado pela unidade Sankhya | | | |

- Processador 3,4 GHz+; RAM do SO à parte (mín. 2 GB ou 10%); SSD NVMe Gen4+ (alto desempenho).
- Latência: **< 0,5 ms** aplicação↔banco; **< 40 ms** usuário↔servidores.
- Produção **dedicada**: sem outros ambientes, aplicações, bancos ou VMs; banco e aplicação em
  máquinas separadas. Fora disso = fora de compliance, sem serviço Sankhya.
- **SGBD homologados:** Oracle XE 18c; Oracle Standard/Enterprise **18c e 19c**; Oracle 26ai (só em
  nuvem OCI, exige Om 4.33+); Oracle AI Database 26ai Free; **SQL Server Express/Standard/Enterprise
  2017 a 2025**. Sempre no último build estável.
- Servidor de aplicação: **somente WildFly** baixado da Central de Downloads Sankhya; Linux
  recomendado (Oracle Linux, Ubuntu, RHEL), 64 bits; Windows Server **2019+**. Certificado digital
  via proxy reverso (Apache/Nginx) em servidor exclusivo.
- Fora do SaaS, **tudo é do cliente**: aquisição, licenças, instalação, atualização, backup,
  validação de backup, expurgo. Nuvem recomendada: Oracle Cloud, AWS, Google Cloud.
- Suporte remoto do Service Desk: **AnyDesk, LogMeIn, TeamViewer** — HTTPS, SSL 256 bits, sem abrir
  portas, banda mínima 200 kbps; acesso irrestrito aos servidores; cliente troca as senhas após cada
  intervenção.
