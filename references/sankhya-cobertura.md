# Mapa de cobertura Sankhya para RFP

Ler inteiro só quando `extract` retornar pendentes (arquivo curto). Formato: **domínio** — T (nativo)
· P/N (gap típico). Artigo, limite e ressalva de cada item → `Grep` em `central-ajuda-artigos.md`.

## Regra de portfólio x parceiro (decisão comercial, 10/12/2026)
A classe segue a forma de venda, não a origem do produto.
- **Nativo do Om → T, sem ressalva de contratação:** Sankhya Despesas, Gestão de Frotas, controle de
  qualidade do Om (amostra, laudo, ciclo de qualidade, status/quarentena de lote).
- **Empresa adquirida pela Sankhya → T (tratar como nativo):** Pontotel (ponto), Vixting (admissão
  digital/assinatura), Lincros (TMS/Tracking), Flowbiz.
- **Portfólio Sankhya → T** com "solução do portfólio Sankhya, contratação/licenciamento à parte":
  Ploomes (CRM), Dhara (gestão de projetos), TMS, Magis5, Neppo, Vidya, Sankhya Tax, Planejamento
  Orçamentário. Nunca R. Gap funcional além do produto → P.
- **Parceiro homologado → R (nomear a solução; sem opção R na RFP vira P):** Mitra, Nettuna, Zydon
  (inclui portal do fornecedor e e-commerce/B2B), BOLT, IA (agentes), Gestão de Não Conformidade e a
  solução "Controle de Qualidade" (RNC, documentos da qualidade, qualificação de fornecedor). R só
  quando o requisito exigir essa solução; amostra/laudo/lote é nativo (T).
- Módulo do Om contratado à parte (Gestão de Pessoas/folha e eSocial, WMS, comércio exterior,
  manutenção de ativos) → T registrando a dependência na justificativa; P se além do módulo houver gap.
- Não usar T de portfólio sem registrar a contratação à parte (erro mais comum nas RFPs revisadas).

## Financeiro
T: contas a pagar/receber, régua de cobrança, baixa por retorno bancário, conciliação OFX/CNAB,
boleto CNAB 240/400, remessa e pagamento em lote, fluxo de caixa projetado x realizado, limite de
crédito por parceiro e grupo, borderô/antecipação, cartões, multimoeda, multiempresa consolidado,
gestão orçamentária (orçado x realizado), DRE gerencial, centro de resultado e rateio, despesas de
viagem e cartão corporativo (Sankhya Despesas).
P: tesouraria avançada, hedge, gestão de covenants, indicadores fora do DRE configurável.

## Fiscal
T: NF-e/NFC-e/NFS-e com contingência, CT-e, MDF-e, motor de cálculo por UF/NCM/CFOP/regime,
exceções fiscais, ST e benefícios, SPED Fiscal/Contribuições, EFD-Reinf, ECD, apuração de créditos,
retenções, importação de XML, Sintegra, comércio exterior (DI, adições, despesas aduaneiras),
validação fiscal prévia com bloqueio, Lalur/e-Lacs e ECF (blocos 0, J, K, M, 9), geração do arquivo
DCTF. Conformidade legal (inclusive reforma IBS/CBS) entra por release.
P: atualização automática de tabelas tributárias (depende de parceiro tributário), calendário de
obrigações com alertas, NFS-e de município com leiaute próprio, NFS-e Padrão Nacional "sem terceiro",
split payment, compensação/restituição de tributos, ECF de imune/isenta.

## Contábil
T: plano de contas parametrizável, roteiros de contabilização automática, balancete/BP/DRE por
empresa e centro de resultado, conciliação entre módulos, rateios, ECD, razão/diário, trilha de
auditoria, provisões via folha, AVP, DFC, DMPL e DLPA.
P: consolidação com plano de contas/norma contábil estrangeira, checklist de fechamento por etapas,
aprovação de ajuste ou lançamento manual por 2º usuário, bloqueio de exclusão de lançamento, notas
explicativas, lançamento recorrente programado, despesa antecipada por competência, período de
ajuste de encerramento.

## Patrimônio
T: ficha patrimonial com responsável/possuidor, bens agregados e componentes, desmembramento,
depreciação (inclusive amortização de intangível), baixa por nota com TOP de baixa/venda.
P: transferência entre local/empresa com termo, depreciação societária+fiscal+gerencial em paralelo,
inventário com lista cega, depreciação por projeto, plaqueta e termo de responsabilidade, valor
mínimo, suspensão de depreciação, estorno de baixa, garantia/seguro/comodato, impairment.

## Terceiro setor (fundação de apoio, OSC)
P/N: fonte de recurso, recurso de projeto em passivo, prestação de contas ao MP, ITG 2002 — nada
nativo documentado; centro de resultado/projeto cobre só parte do controle por projeto.

## Vendas e CRM
T: orçamento e conversão em pedido, tabelas de preço por parceiro/negociação/região/segmento,
alçadas e workflow de aprovação, comissão por meta e faixa, reserva de estoque, bloqueio por
crédito, promoções/kits/descontos progressivos, contratos e faturamento recorrente, grupo econômico,
funil de CRM com etapas configuráveis, atividades e agenda, forecast por probabilidade, app de
força de vendas, importador de leads, integração com marketplaces (Magis5, contratação à parte).
P: versionamento formal de proposta, hierarquia comercial além de vendedor/supervisor/gerente,
divisão do mesmo cliente entre vendedores por família/segmento, lead scoring, roteirização por mapa,
conectores de WhatsApp/e-mail marketing/chatbot, portal de distribuidor, meta por
potencial de mercado, recomendação de mix por IA.
R: loja virtual/e-commerce B2B/B2C (Zydon).

## Suprimentos
T: cadastro nacional/estrangeiro, cotação eletrônica com mapa comparativo, requisição→OC→
recebimento→devolução, alçadas, lead time, contratos, sugestão de compras por histórico/ponto de
pedido/MRP, importação com incoterms e rateio no custo.
R: portal do fornecedor (Zydon; não existe no nativo).
P: avaliação estruturada de fornecedor (score), tratamento de reclamações, contrato de câmbio.

## Manufatura
T: OP com apontamento de material/hora/operação, custo real (MP + MO + GGF), MRP, BOM com revisões
e alternativas, roteiro com tempos e recursos, rastreabilidade de lote, refugo com custo, controle
de qualidade nativo (plano amostral e inspeção no roteiro, laudo por lote/OP, quarentena de lote na
entrada, na produção e na expedição).
P: capacidade finita e sequenciamento (APS), MRP II completo, CEP e capabilidade, ação corretiva/8D
fora da solução de Controle de Qualidade, manutenção preditiva, simulação de gargalos, parâmetros de
processo por OP, workflow de aprovação de OP, integração com CLP/sensores.

## Estoque e WMS
T: múltiplos locais, lote e validade com bloqueio, endereçamento, endereçamento dinâmico por regra
de armazenagem (WMS), estoque mínimo/máximo/ponto de pedido, inventário cíclico e anual com ajuste,
consignação e demonstração com acerto, coletores e código de barras, picking/conferência/expedição.
P: RFID, lote econômico, produto perigoso (ONU/FISPQ).

## Logística
T: entrega e faturamento parciais, CT-e, MDF-e, logística reversa, custos de importação rateados,
integração nativa com o WMS, gestão de frotas (veículos, preventiva, multas, rateio por veículo).
P: cotação e contratação eletrônica de frete, etiqueta e rastreio por transportadora, roteirização,
SLA por cliente/região com alerta, OTIF e índice de avaria, agendamento com janela de horário,
avaliação de performance de transportadora, app de motorista/canhoto digital (vários desses viram T
quando o requisito aceita TMS/Tracking).

## Assistência técnica
T: OS com roteiro, técnico e apontamento, faturamento de serviço com NFS-e, remessa/retorno de
garantia e troca, remessa para demonstração com prazo, histórico único com o CRM.
P: base instalada (equipamento do cliente), cobertura e prazo de garantia, processo de recall,
base de conhecimento pesquisável, SLA com escalonamento, decisão de destino na logística reversa.

## Engenharia de produtos
T: hierarquia de grupos multinível, revisão de produto, estrutura alternativa, características e
anexos, similares/substitutos, custo por projeto, estrutura consumida direto pela produção.
P/N: PLM completo (ECO/ECR, workflow de engenharia), versionamento e visualização de arquivo CAD,
parâmetros dimensionais por cliente, aprovação formal de revisão de estrutura.

## BI e Analytics
T: dashboards padrão e livres, drill-down até o documento, rentabilidade, margem, alertas por regra
e agendamento, tabela dinâmica, exportação Excel e consumo por Power BI, BI mobile.
P: geração automática de insights por IA, modelos preditivos de demanda/preço/comportamento.

## Tecnologia
T: SaaS com SLA, web + apps, perfis e permissões granulares, backup com retenção e restauração,
API REST e SOAP, multiempresa/multifilial, auditoria com valor anterior e novo, 2FA/MFA, camada de
customização (Addon Studio / eventos programáveis) preservada nas atualizações, escalabilidade.
P: paridade total de rotinas no app, eliminação de intercompany na consolidação, LGPD no que toca
consentimento/portabilidade/exclusão sob demanda, conector pronto para Zapier/Make/Celonis/MuleSoft.

## Pricing
T: formação de preço por custo com markup e margem, tabela por segmento/canal/unidade, política de
desconto com alçada, margem em tempo real no pedido, histórico de preço por cliente, painel de margem.
P: markup por cliente/grupo com exceção aprovada, versionamento de markup com aprovação,
elasticidade de demanda, precificação dinâmica.
N: inteligência de preços de concorrência (dado não existe no ERP e depende de provedor externo).
