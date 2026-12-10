# Artigos da Central de Ajuda validados em RFP

Artigos de ajuda.sankhya.com.br que já decidiram classe em RFP real (revisão de RFPs, 09-10/12/2026,
confirmada no RAG). **Não ler inteiro:** `Grep -i` pelo termo do requisito e ler só as linhas achadas.
Citar o nome do artigo/tela na justificativa. URL: `https://ajuda.sankhya.com.br/hc/pt-br/articles/<id>`.
Produto do ecossistema segue a regra de portfólio/parceiro de `sankhya-cobertura.md`.

Formato (uma entrada por linha): `Tema | Classe | Artigo (id) | Ponto decisivo`. O que vem depois
de ";" no ponto decisivo é limite ou gap: citar na justificativa.
Seções: Financeiro · Fiscal · Contábil · Orçamento · Custos · Patrimônio · Vendas e CRM · Suprimentos · Manufatura · Qualidade · Estoque e WMS · Logística · Manutenção · Pessoas · Comércio exterior · Projetos e serviços · Atendimento · E-commerce · BI e Analytics · Tecnologia · Outros · Sem artigo · Ebooks.

## Financeiro
DDA vinculado aos títulos | T | Busca DDA (41691926456215) | Busca DDA vincula boleto a título por CNPJ/valor/vencimento com status pendente; não é a modalidade do EDI
Cobrança por API com boleto híbrido e PIX | T | Boleto rápido API (5840766689559) | Boleto simples e híbrido com QR Pix; PIX API com baixa automática (32562623991959)
Conciliação bancária só de divergências e tarifas | T | Conciliação Extrato Bancário (360044606214) | Lançamentos só do extrato (tarifas) são gerados já baixados e conciliados; contábil via contabilização da baixa
Compensação com adiantamento e leaseback | T | Baixa Automática - Compensação de Títulos na Baixa (360045115773) | Compensação entre receitas e despesas do mesmo parceiro liquida adiantamento e compra x locação
Normalizar arquivos de clientes em layout distinto | C | Importação de Lote / Layout de Processamento de Arquivo (360045116513) | Não há importador nativo por layout de cliente (ex.: relatório de descarga); exige desenvolvimento
Renegociação de inadimplentes | T | Renegociação de Títulos (360045115393) | Gera novas parcelas com juros/desconto vinculadas às originais; parâmetros RENMENOR/RENDESCMAIOR
Capital de giro e NCG | T | Gerente On-line - Ciclo Operacional Financeiro (360045109613) | Ciclo operacional/financeiro e NCG nativos no Gerente On-line (37936181055255)
Aglutinar retenções em um único pagamento | T | Renegociação de Títulos (360045115393) | Renegociação agrupa vários títulos em um único documento a pagar
Retorno bancário automático | T | Boleto Rápido via API - baixa automática (39386879796887) | Baixa automática só via API de banco credenciado; demais por upload do retorno; FTP não documentado
Status de título protestado | T | Gerência de Cobrança (360044606894) | Relatório de vencidos/pagos é configurável; status de protesto só existe no Boleto Rápido via API
Boleto com QR Code Pix | T | Como realizar emissão de boleto rápido híbrido (37701578065175) | Boleto híbrido traz QR Code Pix junto do código de barras
Envio automático de boleto e DANFE por e-mail | T | NF-e 1.6 Envio de Boleto e Danfe por e-mail (17523412645783) | Envio na confirmação da nota, configurado na TOP e no parceiro
Juros e multa atualizados na cobrança | T | Agendador para Cálculo de Juros/Multa (360044606314) | Valor atualizado com juros e multa até a data da cobrança
Autorização de pagamento por alçada | T | Como habilitar Liberação de Autorização de Pagamento (360044034574) | Evento 24 exige liberação por alçada antes do pagamento; etapas extras via Flow
Bloqueio de lançamento/baixa com data futura | T | A data de lançamento deve respeitar Dias para lançamentos futuros (9329869905943) | Parâmetro DIASFUTURO por usuário limita lançamento e baixa em datas futuras
Prazo mínimo de pagamento na negociação | T | Tipos de Negociação (360045109173) | Campo Prazo mínimo no tipo de negociação; mesma tela tem taxa % de juros/desconto e flag Ativo
Adiantamento a fornecedor sinalizado na compra | T | Compensação de Crédito ou Débito em Compra ou Venda (360044601914) | AVISARDEBFOR avisa débito do fornecedor na nota de compra; Compensação Financeira acerta vários títulos
Provisão de despesa a partir do pedido de compra | T | Processo financeiro - Provisão de Despesas (4418143751319) | Pedido gera provisão no fluxo projetado e vira real no faturamento; estorno contábil automático não documentado
Nota de débito | T | Como emitir Nota de Débito (Tipo 06) (40100269106839) | Nota de débito nativa como documento tipo 06
Consulta Serasa e QSA | C | Descontinuação Consulta Serasa (24825380410391) | Integração Serasa nativa foi descontinuada; data da última consulta e atualização do QSA exigem desenvolvimento
Bloqueio por análise de crédito vencida | C | Tipos de Liberação de Limites (360049307294) | Evento 77 (análise expirada) dependia do opcional Serasa, descontinuado; sem ele é customização
Limite de crédito por linha de negócio | C | Cadastro de Parceiros (360044594494) | Nativo limita por grupo de tipo de título; por linha de produto só simulando um tipo de título por linha
Limite de crédito consolidado pela matriz | T | Evento 3 - Limite de Crédito (360046855933) | LIMCREDMATRIZ consolida o limite no parceiro matriz/convênio que agrupa os CNPJs
Reembolso de despesas (T&E) com comprovante web/app | T | Como registrar despesas e enviar um relatório para aprovação na WEB (42428259389719) | Colaborador lança despesa com comprovante e envia relatório para aprovação
Política de despesas de viagem (T&E) | T | Como criar e configurar políticas de despesas (42428240159511) | Políticas com limites configuráveis validam elegibilidade da despesa
Reenvio de remessa após alteração de título | T | Ocorrências de Remessa (360044606374) | Alteração de título já enviado sai como ocorrência na remessa seguinte; não precisa remontar o arquivo
Layout bancário customizado por banco | T | Como configurar o arquivo de remessa bancária (5742188701079) | Layouts de remessa/retorno construídos ou importados por banco; 'todos os bancos' depende de layout configurado
Agrupar títulos em um pagamento/recebimento | T | Como realizar a formação de duplicatas (37722204003223) | Formação de duplicatas agrupa títulos do parceiro mantendo a origem; boleto agrupa por parceiro/vencimento
PIX com QR dinâmico e conciliação | T | PIX imediato (36268652893591) | QR/copia e cola e retorno nativos; pagamento TED/PIX sai por CNAB (PIX CNAB, 4413021641495)
Fluxo de caixa com inadimplência esperada | T | Análise do Fluxo de Caixa (32316762782487) | Parâmetros de inadimplência entram na projeção do fluxo
Fluxo de caixa por centro de resultado | T | Fluxo de Caixa (360051904053) | Fluxo sai das movimentações; na tela nova o Fluxo Projetado só filtra conta/empresa, não CR
Limite de crédito calculado por fórmula | T | Cálculo de Limite de Crédito (360045114933) | Limite recalculado por regras; venda acima do limite vai a usuário liberador (37704421571607)
PDD (devedores duvidosos) | T | Como configurar e contabilizar Devedores Duvidosos (37832917870999) | Provisão, contabilização e reversão da PDD nativas
Empréstimos com juros e amortização | T | Controle de Empréstimos e Adiantamentos (32422186136983) | Gera parcelas com juros simples/compostos/amortização constante; carência não evidenciada
Cheques: numeração e devolução | T | Alíneas de Devolução de Cheques (360045114713) | Devolução por alínea nativa; numeração por conta em Impressão de Cheques (360045115313)
Adiantamento de viagem e prestação de contas | T | Como solicitar um adiantamento pela WEB (42428234911767) | Adiantamento com aprovação e políticas por colaborador/grupo (42428240159511)
Cobrança recorrente em cartão via gateway com baixa automática (Nettuna) | R | Processamento arquivo de retorno cartão de crédito (360044606994) | Boleto/CNAB e baixa por API são nativos; recorrência em cartão via gateway depende da Nettuna
DDA do lado recebedor (mandato do cliente, débito autorizado) (Nettuna) | R | Busca DDA (41691926456215) | DDA nativo é do lado pagador; mandato/débito autorizado do cliente depende da Nettuna
Cartão corporativo (Sankhya Despesas) | T | Como configurar as funcionalidades do Sankhya Despesas (42428239516567) | Despesa paga com cartão corporativo e devolução na reprovação (42428282790935); limites por cargo/categoria não detalhados

## Fiscal
NFS-e Padrão Nacional | P se a RFP exige "sem terceiro/sem custo por documento"; senão T | Emissão da NFS-e Padrão Nacional via Micro Serviço (22378207317783) | Emissão passa por Micro Serviço integrado a parceiro transmissor; custo por documento = validar com comercial
Split payment (reforma tributária) | P | Rateio de IBS e CBS por parcela (43367764153111) | Rateio por título existe; envio aos PSPs depende de regulamentação
ISS retido / NFS-e por município | T se o município consta na lista | Lista de municípios com modelo de NFS-e | Conferir o município do cliente na lista
Lalur/e-Lacs (lucro real) | T | Registros atendidos nativamente na ECF (43542133412247) | Blocos 0, J, K, M e 9 nativos
ECF de imune/isenta | P | Registros atendidos nativamente na ECF (43542133412247) | Bloco U só abertura/encerramento; quadros preenchidos no PVA
EFD-Reinf com status de transmissão | T | EFD - Reinf (360045116553) | Status Pendente, Enviado, Aguardando Correção e Finalizado, com retorno R-5001/R-5011
Registros C195/C197 e crédito presumido automáticos | T | Configurações de Ajustes de Apuração (360045110593) | Ajuste por item/nota com fórmula e filtros (inclusive SQL) gera C195/C197 sem editar o TXT
Bloco H e Bloco K alimentados pelo estoque | T | Perguntas frequentes - Bloco K (4830523746583) | Blocos H e K do SPED Fiscal gerados a partir do estoque
Devolução e carga recusada a partir da nota de origem | T | Portal de Vendas - Botão Outras Opções (360044604014) | Devolução copia cabeçalho da nota de origem; NF-e de devolução via Recusa; TOP pode exigir nota de origem
Remessa com fim específico de exportação | T | E0356 Rejeição movTempBens fim específico de exportação (37224606214423) | NF-e com vínculo 3 e CFOP 5501/6501 parametrizáveis (CFOPTRIBEXPORT); registro 1100 não verificado
Entrada pelo XML com MD-e/DF-e | T | MD-e - Manifestação do Destinatário (4420683208727) | DF-e captura o XML na SEFAZ e o Portal de Importação de XML gera a nota; NFS-e municipal depende do município
Exceções de alíquota PIS/COFINS por CFOP/grupo do parceiro | T | Alíquotas de COFINS (360045108813) | Exceção por CFOP, finalidade, origem ou grupo do parceiro; não combina várias variáveis na mesma regra
Responsável pelo recolhimento do ISS retido | T | Especificações sobre a emissão de NFS-e no padrão nacional (36292338574743) | Campo Tipo de Retenção do ISS: não retido, retido pelo tomador ou pelo intermediário
Livro/mapa de ISS prestado e tomado independente do padrão municipal | T | ISS sobre Serviços Tomados (32580700816279) | Livro de ISS é interno; independe de o município usar NFS-e nacional ou leiaute próprio
CPRB / desoneração da folha | T | Configurações para o evento R2060 da EFD-Reinf (4412602452887) | CPRB parametrizada por atividade e enviada no R-2060; saiu do bloco P da EFD Contribuições em 2025
DIRF / retenções de terceiros | T | Configurações eventos REINF Grupo 4000 (11814510069271) | DIRF extinta; retenções vão no R-4010/R-4020. IR sobre folha segue pelo eSocial, não pela Reinf
Apuração de PIS/COFINS e livro de apuração | T | Tela EFD - Contribuições PIS/COFINS (42347161661079) | Cumulativo e não cumulativo nativos; ERP traz relatório de conferência, bloco M é finalizado no PVA
EFD Contribuições só com notas com direito a crédito | T | Como gerar notas de entrada sem direito a crédito na EFD Contribuições (4415998912407) | C100 considera por padrão só entradas com CST de crédito (50 a 66)
Crédito de PIS/COFINS sobre ativo imobilizado | T | Configurações Registro F120 EFD Contribuições (4414373930263) | Crédito sobre depreciação ou aquisição do imobilizado nativo (F120)
PIS/COFINS sobre receitas financeiras | T | Painel de Auditoria de PIS/COFINS - Receitas Financeiras (10135864060183) | Cálculo pela natureza financeira e escrituração no F100, com contabilização
Consulta de situação cadastral na Receita/Sintegra | T | Manual Consulta Cadastral de CNPJ (42427115900823) | Consulta Receita, Sintegra, Simples e Suframa em lote; app trabalha com franquia de consultas
Validação do XML de entrada contra o pedido de compra | T | Evento 68 no Portal de Importação de XML (15082837906327) | Divergência física/fiscal entre XML e pedido gera evento 68 de liberação
Bloqueio de nota em duplicidade pela chave | T | Parâmetros - Portal de importação de XML (360051315453) | Mesmo XML/chave não é importado de novo
Captura automática de XML por e-mail | T | Gestão de compras - Importação de XML via leitura de e-mail (6043704187799) | Leitura de caixa de e-mail importa XML de NF-e; encaminhamento ao fiscal via Flow
Aviso de vencimento do certificado digital | T | Configurações para NF-e (360044601734) | Parâmetro AVISAVCTDIGITAL avisa vencimento próximo do certificado
Lote de GNRE | T | Geração de Lote GNRE (360045115053) | Envio do lote de GNRE ao portal via webservice
Apuração de ICMS gera título a pagar | T | Registro de Apuração do ICMS (360045116153) | Botão da apuração gera título no financeiro, contabilizado pela rotina de agendamento
Devolução referenciando a NF de origem | T | Como referenciar a NF de origem em devoluções (39311437302423) | TOP de devolução referencia a NF de origem; via XML o vínculo usa o refNFe
Falta ou avaria no recebimento | T | Recebimento de Mercadorias (360044613034) | NF autorizada não se corrige; divergência no recebimento é tratada por devolução de compra
Atualização de alíquotas IBS/CBS por ano de transição | T | Tela Cadastro de Alíquotas IBS — Reforma Tributária (33820442146199) | Alíquotas CBS/IBS por ente e ano informadas em tela (configurável); carga automática de tabela segue P
Fornecedor optante do Simples: alíquota de ISS retido | T | Destaque de ISS para Optante Pelo Simples Nacional (15924336194711) | Flag Optante Simples no parceiro com alíquota própria; alíquota só é usada quando há retenção
Base de cálculo sobre preço bruto | T | Impostos (360044599834) | Base bruta ou líquida configurável no cadastro de impostos, sem customização
CPRB / desoneração da folha | T | Ajustes p/ CPRB (360045115893) | CPRB nativa por empresa; produto marcado como enquadrado no Reintegra/Prev. (art. 360045112113); R2060 no Reinf
DIFAL por UF de origem/destino | T | Guia de Configuração do DIFAL (34454524325143) | DIFAL calculado por configuração de alíquotas de ICMS por UF, sem customização por estado
Saldo credor de PIS/COFINS na transição | T | Tela Controle de Créditos PIS/COFINS (360044595794) | Tela nativa controla saldos credores remanescentes de PIS/COFINS
Busca de NF-e emitidas contra o CNPJ (varredura) e MD-e | T | MD-e - Manifestação do Destinatário (4420683208727) | Distribuição DF-e + ciência/confirmação/desacordo nativos; XML entra pelo Portal de importação (360044594354)
NF-e direta à SEFAZ sem middleware, com reenvio | T | SanNFE (360044599794) | Emissão direta pelo SanNFe, com reenvio automático após falha; não exige middleware
Envio automático de XML, DANFE e boleto ao cliente | T | Envio de XML, PDF da NFS e boleto por e-mail (4429330688279) | Envio nativo pós-autorização substitui RPA/SMTP externo; SMTP configurado na tela Usuários
Certificado digital por empresa emissora | T | Como realizar a conferência do Certificado Digital - Console NFe (37886668069143) | Certificado por empresa do grupo; múltiplos CNPJs emissores na mesma base
ISS por cidade, serviço e parceiro | T | Cadastro de Alíquotas de ISS (360044601014) | Alíquota de ISS por cidade, serviço, empresa e parceiro
DIFAL/ST com financeiro da GNRE | T | Financeiro de impostos sobre NF-e (GNRE) (37999968114583) | Valor apurado gera o financeiro da GNRE automaticamente
CT-e de subcontratação e redespacho | T | Como lançar um CT-e Subcontratação (38015344555287) | Subcontratação e redespacho (38015389196695) nativos
Captura de NFS-e tomada direto das prefeituras (XML/API com credenciais municipais) (Sankhya Tax) | T | Sankhya Tax - Processamento NFS-e (31586644514839) | Captura via ASIS com token por município; depende do município. Carga por PDF não evidenciada
Auditoria de documentos e SPED com alertas antes da transmissão (Sankhya Tax) | T | Sankhya TAX - Auditoria de Documentos e SPEDs (37961161865879) | Aponta inconsistências antes da obrigação; blocos H/K nativos
DCTF: geração do arquivo | T | Geração do Arquivo DCTF (6594908066583) | Livros Fiscais » Conexão, nativo desde a 4.13; calendário de obrigações com alertas não tem artigo (P)

## Contábil
Ajuste a valor presente (AVP) | T | Contabilização de Financeiros com AVP (360044598734) | Rotina nativa para financeiros de longo prazo
DMPL e DLPA | T | Como elaborar DMPL e DLPA (37834359307159) | Nativo
DFC | T | DFC (37834437867671) | Nativo
Notas explicativas | P | Como elaborar Notas Explicativas (37834641236375) | Cadastro por período vinculado ao demonstrativo; quadros automáticos não
Fechamento por etapas / checklist | P | Auditoria dos Lançamentos Não Contabilizados (7216965492631) | Aponta pendências dos módulos; checklist por etapas não existe
Perfil somente consulta (auditor) | T | Controle de Acessos (360044596854) | Permissão por grupo de usuários em Configurações » Controle de Acessos » Acessos
Níveis do plano de contas | T | Plano de Contas (360044608054) | Níveis definidos pela máscara do parâmetro MASCPLANCTA; sem limite documentado
Impedir exclusão de lançamento efetivado | P | Lançamentos Contábeis (360045116173) | Tela permite excluir; bloqueio depende do fechamento contábil e de permissão
Consolidação de empresas e filiais | T | Consolidação de Empresas (360045116313) | Consolida empresas de origem numa empresa destino com recomposição de saldo; filial/unidade = empresa no Sankhya
Plano de contas gerencial e DRE com EBITDA | T | Demonstrativos Contábeis - DRE, estrutura configurável e indicadores EBITDA/margem (39229659689239) | Estruturas de DRE configuráveis dão a visão gerencial alternativa; EBITDA/margem como indicador da estrutura
Plano referencial DE-PARA (ECD) | T | Ebook ECD (registro I051) (20434777088023) | Vínculo de várias contas ao plano referencial da RFB pelo registro I051 da ECD
Importação do plano de contas | T | Como importar planilha de Plano de Contas (44011877232535) | Formatos aceitos: planilha XLSX e importação a partir de arquivo da ECD; citar ambos se a RFP pedir formatos
Centro de resultado obrigatório por conta | T | Plano de Contas, marcação Centro de Resultado Obrigatório (360044617593) | Marcação na conta exige CR no lançamento; linha de negócio entra por projeto ou nível de CR
Histórico padrão com complemento automático | T | Ebook Gestão Contábil 2.10/2.11.2 (Histórico Padrão) (6422445057943) | Histórico padrão + complemento por variável na TOP de contabilização; texto livre e edição posterior também nativos
Bloquear lançamento com histórico em branco | T | Empresa (Contabilidade), aba Lançamentos (360044607994) | Basta deixar desmarcado "Aceitar histórico zero" no cadastro da empresa
Cópia de lote contábil | T | Lotes Contábeis: Cópia de Lotes entre Empresas (37367279033495) | Rotina nativa copia lote, inclusive entre empresas; duplicação de lançamento também disponível
Importação de lançamentos contábeis/custos | T | Importação de Lote TXT/XML/XLSX (360045116513) | Formatos aceitos TXT, XML e XLSX; citar na resposta quando a RFP pede formatos
Zeramento de contas de resultado | T | Zeramento de Contas (360045116453) | Gera lote de zeramento das contas de resultado na apuração, com estorno possível
Drill-down do lançamento até o documento de origem | T | Lançamentos Contábeis (Detalhes do lançamento) (360045116173) | Detalhes trazem a chave do documento de origem; lançamento manual não tem rastreio. Não orçar horas
Fechamento de período bloqueando todas as origens | T | Configuração Fechamento Contábil/Fiscal (360044595654) | Data limite por empresa bloqueia lançamentos de todas as áreas integradas (financeiro, compras etc.)
Reabertura controlada de período | T | Liberação de Bloqueio Contábil (360048409753) | Liberação por usuário liberador, empresa, rotina e período; substitui "reabrir período" com aprovação
Provisão de IRPJ/CSLL (lucro real) | T | Apuração do Regime Normal - Lucro Real (360044607314) | Apuração IRPJ/CSLL nativa; geração automática do lançamento de provisão não confirmada
Conciliação contábil x módulos de origem | T | Como realizar a Conciliação de Contas (37833429957527) | Conciliação de contas contra financeiro/estoque nativa; há dashboard de auditoria inventário x contabilidade
Balancete comparativo mês a mês | T | Balancete Comparativo (360044595774) | Balancete comparativo de 12 meses a partir da referência, com acumulado nas contas sintéticas
Contabilização automática agendada | T | Contabilização de Custo (35855713859863) | Agendamento da contabilização integra financeiro, notas, livros e custo; PDD não verificada
IFRS 16: ROU como bem e separação juros/principal | T | Cálculo da Depreciação Mensal (360053497654) | Vale só se o ROU for cadastrado como bem; juros x principal via AVP (360044598734). Anexo de contrato nativo
IFRS 16: passivo, evolução do ROU e conciliação com cronograma | C | Contabilização de Financeiros com Ajuste ao Valor Presente (360044598734) | Nenhum artigo de IFRS 16/CPC 06; só AVP de títulos. Relatórios e conciliação do arrendamento exigem construção
Máscara do centro de resultado | T | Máscara para Centro de Resultado (360044596294) | Codificação do CR por máscara, até 4 níveis
Amarração natureza x CR x grupo de produto | T | Central de Certificações (360045110053) | Limita combinações natureza x CR, grupo de produto e TOP no lançamento
Repetir lançamento de meses anteriores | T | Lançamentos Contábeis (360045116173) | Duplicação de lançamento existente é nativa; recorrência programada não
Um projeto rateado em vários centros de resultado | T | Como ratear títulos de despesas (37723042810007) | Rateio por CR e projeto no título; receita em 37700776300311
Reabertura controlada de período | T | Lote Contábil: Reabertura de Lote (37370007485079) | Reabertura de lote controlada; trilha de auditoria da reabertura não detalhada
DRE por empresa e consolidada | T | Demonstrativos Contábeis - DRE (39229659689239) | Seleção de empresas com consolidação automática e comparação de períodos lado a lado
Segunda dimensão além do centro de resultado | T | Lançamentos Contábeis (360045116173) | Campo Projeto (Utiliza Projeto) funciona como segunda classificação nos relatórios
Razão auxiliar e plano referencial | T | Plano de Contas (360044608054) | Cód. Razão Auxiliar (cliente/fornecedor/banco) e vínculo com conta referencial no plano
Rateio por critérios parametrizados | T | Critérios de Rateio (360044606574) | Rateio por conta/CR com critérios cadastrados, visível nos gerenciais
DIPJ / declarações contábeis | T | Quais as configurações necessárias para geração da DMPL/DLPA (360049965333) | DIPJ foi extinta e substituída pela ECF; responder pela ECF

## Orçamento
Transferência, antecipação e suplementação orçamentária | T | Transferência Orçamentária (360048880094) | Transfere saldo entre naturezas/CR/projetos; previsto só muda em meses futuros (15257095320215)
Liberação de lançamento que excede orçamento | T | Liberação de Limites Orçamentários (360044609834) | Excesso orçamentário exige usuário liberador
Compromissos (encumbrance) de compras no orçamento | P | Planejamento de Metas/Orçamentos (360044609814) | Compromissos de compra (VGFCOMPROM) entram no orçado; integração plena com contratos não evidenciada
Periodicidade do orçamento | T | Metas Gerenciais (360044608534) | Periodicidades semanal a anual; diário e plurianual não evidenciados
Orçado x realizado por empresa, filial, CR, projeto e conta, com saldo e relatórios filtráveis (Planejamento Orçamentário) | T | Planejamento Orçamentário Contábil (360045111473) | Orçado x realizado com desvio por conta/departamento/natureza; realizado vem da contabilidade. Portfólio Sankhya, licença à parte
DRE do orçamento e resultado projetado (EBITDA, margem, lucro líquido) (Planejamento Orçamentário) | T | Como o Planejamento Orçamentário está organizado (42950938874263) | DRE orçado x realizado por conta/CR/empresa; DRE contábil tem estrutura configurável com EBITDA/margem (39229659689239)
Orçamento OPEX/CAPEX por empresa, filial, CR, projeto, natureza e conta, inclusive financeiras e impostos, em competência (Planejamento Orçamentário) | T | Planejamento Orçamentário (360044609874) | Bases por empresa/natureza/CR/projeto; campo Tipo de Data define competência; aviso/bloqueio de despesa excedida
Carga do orçamento por planilha e digitação manual (Planejamento Orçamentário) | T | Configuração da Estrutura de Metas/Orçamentos (360044609794) | Importar Planilha nativo na estrutura do orçamento; lançamento manual também
Consolidação de orçamentos de empresas, filiais e unidades (Planejamento Orçamentário) | T | Planejamento Orçamentário (360044609874) | Base de planejamento por empresa consolida as unidades
Cenários e versões do orçamento: cópia de período anterior, comparação lado a lado e versões de forecast (Planejamento Orçamentário) | T | Planejamento de Metas/Orçamentos (360044609814) | Cenários salvos, Copiar planejamento anterior, Comparar cenários e versões Forecast; rolling que troca meses realizados não evidenciado
Aprovação e bloqueio de alterações do orçamento com segregação de funções (Planejamento Orçamentário) | T | Aprovação Planejamento Orçamentário (360045107353) | Solicitante e liberador separados; liberador não altera valores; negação registrada
Visão do orçamento restrita à responsabilidade do gestor (Planejamento Orçamentário) | T | Como o Planejamento Orçamentário está organizado (42950938874263) | Link do gestor escopado; limites por CR (aba Limites Orçamentário) e parâmetro RESCRTRANORCA
Reserva de orçamento (compromisso) abatida em requisições e pedidos (Planejamento Orçamentário) | T | Configuração da Estrutura de Metas/Orçamentos (360044609794) | Marcação Compromisso reserva o valor previsto para requisições e pedidos
Notificações proativas do ciclo orçamentário (Planejamento Orçamentário) | P | Aprovação Planejamento Orçamentário (360045107353) | Liberação notifica responsáveis e tarefas do Flow avisam por e-mail; push e marcos do ciclo não evidenciados

## Custos
Rateio de custos indiretos parametrizável | T | Rateio dos Custos, fração real e contábil (360045113793) | Rateio por critérios parametrizáveis em fração real e contábil; títulos de despesa rateáveis (37723042810007)
Projeto como dimensão contábil | T | Projetos (360045109073) | Exige "Utiliza Projeto" na empresa (360044607994); máscara MASCPROJETO limita a 4 níveis
Custo previsto x realizado por OP | T | Análise de Custo previsto x realizado (34851556052503) | Custo pela ficha técnica (MP, tarifas, recursos) comparado ao realizado por OP/nota
Recálculo de custos agendado | T | Agendador para Recálculo de Custos (360044594294) | Custo por movimentação, recálculo agendável e após alteração retroativa (360044594214)

## Patrimônio
Intangível (amortização) | T | Como calcular depreciação de bens patrimoniais (37827266925207) | Depreciação, amortização ou exaustão por taxa/vida útil
Responsável / possuidor do bem | T | Ficha Patrimonial (360044601414) | Painel Responsável/Possuidor
Baixa de bens (venda, perda) | T | Configurações para Baixa de Bens (4414497502103) | Baixa por nota com TOP de baixa/venda e cálculo do saldo a depreciar
Inventário de bens | P | Inventário de Bens (360047610993) | Contagem por empresa e departamento, coletor com importação
Ajuste de inventário | P | Ajuste de inventário de bens (37807240474263) | Corrige departamento e baixa os não localizados
Depreciação por projeto | P | IMOB_E00042 (36223230303767) | Projeto entra pelo departamento do bem
Transferência em lote com termo | P | Ebook Patrimonial (3.11.3) | Transferência nativa só entre departamentos; local/empresa via nota, sem termo padrão
Depreciação societária + fiscal + gerencial em paralelo | P | Ebook Patrimonial (método de depreciação) | Dois critérios nativos: tradicional e mais-valia (Lei 11.638)
Plaqueta e termo de responsabilidade | P | Ebook (só conceito) | Sem rotina documentada de impressão
Taxa de depreciação própria e acelerada | T | Cadastro de Produtos, sub-aba Taxas Específicas (360045112113) | Taxas específicas por bem permitem taxa da instituição em vez da fiscal e depreciação acelerada
Depreciação pela nova vida útil | T | Cálculo da Depreciação Mensal (360053497654) | Cálculo por vida útil revisada; depreciação, amortização ou exaustão (37827266925207)
Razão auxiliar do imobilizado | T | IMOB_E00023 / Geração de Lote de Depreciação (26123130884119) | Detalhe fica no Patrimônio e a contabilidade recebe lote fechado de depreciação e baixa
Bem vinculado à NF de compra, impostos e CIAP | T | Cadastro de Produtos, sub-aba Bens (360045112113) | Sub-aba Bens guarda impostos recuperáveis e CIAP 1/48; crédito PIS/COFINS pelo F120 da EFD (4414373930263)
Cadastro do bem a partir da nota de compra | T | Como cadastrar bens patrimoniais a partir do lançamento da nota (37806449959575) | Bem nasce da nota com valor, fornecedor e departamento; código do bem com numeração automática
Benfeitoria em imóvel | T | Ebook Gestão Patrimonial (11222933757079) | Benfeitoria controlada como bem agregado ao imóvel

## Vendas e CRM
Comissão proporcional ao recebimento | T | Fechamento de Comissão (360044607034) | Comissão pela data da baixa é proporcional ao recebido, inclusive renegociação; cobre regra de inadimplência
Comissão por fórmula e de gerente | T | Cálculo de Comissão por Fórmula (360044603954) | Fórmula por vendedor e comissão de gerente (CALCCOMGER); fechamento gera financeiro ou folha
Bloqueio de venda para cliente inativo | T | Tipos de Liberação de Limites (360049307294) | Evento 9 (tempo inativo) bloqueia a venda e pede liberação
Alçada de pedido por cliente, grupo ou região | C | Como controlar fluxo de aprovação e liberar limite de crédito (37704421571607) | Alçada por valor é nativa; condicionar a cliente/grupo/região exige evento personalizado
Alerta de vencimento de tabela de preço | C | Ações Agendadas (360045110653) | Tabela de preço não tem validade nativa; alerta só com ação agendada customizada
Simulação de reajuste de tabela de preço | T | Negociação e Simulação de Preços (360044596914) | Simulação de preço e tabela derivada por percentual nativas
Status da produção no pedido de venda | T | Portal de Vendas - Gerenciando Status de Pedidos (360044604014) | Status da OP vinculada aparece no pedido; fase detalhada e data prevista pedem dashboard
Portal do cliente (pedidos, 2ª via, reclamações) | C | 06. Como acessar o Portal do Cliente (44008726158359) | Portal do Cliente da Central é de suporte Sankhya; portal de autoatendimento do cliente final não existe
Encerramento automático de pedido pendente por prazo | C | Processo de vendas (4904133532823) | Encerramento de pedido pendente é manual ('não pendente'); automático por prazo exige desenvolvimento
Consulta de crédito em bureau externo no pedido | C | Cadastro de Parceiros (360044594494) | Consulta de crédito nativa só via provedor já integrado (EDZ); outro bureau exige integração
Pedido mínimo por parceiro/cidade/região | T | Tipos de Liberação de Limites (360049307294) | Evento 74 - venda mínima por parceiro/cidade/região com bloqueio; por vendedor/canal não aparece
Bloqueio de preço fora da tabela | T | Valor unitário não pode ser menor que o preço de tabela - BLOQVLRMENORTAB (9032664819223) | Parâmetro bloqueia só preço abaixo da tabela; acima não é bloqueado
Tabela de preço com vigência futura e histórico | T | Tabelas de Preços (360044603854) | Campo Dt. Vigor mantém histórico e permite vigência futura
Roteiro de visitas em mapa e georreferenciamento | T | Agenda e Sequência de Visitas - Operação (42948958936215) | Sequência de visitas com mapa no app de vendas e Mapa de Clientes; roteirização otimizada segue P
Pedido e visitas offline com sincronização | T | Dados Offline e Sincronização (42948997480727) | App opera offline e sincroniza depois (pedidos, contatos, atividades)
Entradas pendentes na consulta de disponibilidade | T | Consulta de Produtos (360045109353) | Painel Entradas Pendentes mostra compras colocadas com data prevista
Campanha de venda aplicada no pedido | T | Como criar uma campanha de venda? (44012035038743) | Campanhas cadastradas aplicam condições automaticamente no pedido
Projeção de vendas por histórico | P | Projeção de Pedidos (42951391319319) | Tela Projeção de Pedidos existe, mas foi avaliada como cobertura parcial da projeção parametrizada
Comissão sobre liquidação/margem com estorno de devolução | T | Fechamento de Comissão (360044607034) | Base faturamento, liquidação ou margem; devoluções descontadas (art. 38016083545879); integra Financeiro/Folha
Faturamento de vários pedidos em uma nota | T | Faturamento de Pedidos/OS (360044604694) | Nota única para vários pedidos com rastreio; também fatura horas de OS executadas
Contratos: faturamento com NF-e e NFS-e e comissão | T | Faturamento de Contratos (360044604654) | Contrato gera NFS-e e financeiro; itens com TOP distinta geram notas separadas; comissão vai na nota
Faturamento agrupado de contratos com desdobro por contrato | P | Como realizar o faturamento agrupado dos contratos (37863116553879) | Agrupamento em uma NFS-e é nativo; desdobro/rastreio por contrato na nota não evidenciado
Reajuste de contrato por índice e por item | T | Reajuste de Contratos Ativos (360045113573) | Reajuste por índice com data distinta por item (última ocorrência); pendências em 37880269064599
Provisão financeira automática do contrato | T | Como registrar provisões financeiras do contrato (37861682782231) | Inclusão do contrato gera provisões de receita/despesa no financeiro
PDV: NFC-e offline, TEF e fechamento de caixa | T | NFC-e - Nota Fiscal de Consumidor Eletrônica (360044599694) | Contingência off-line da NFC-e; TEF/CMC7 (360044606534) e fechamento por forma de pagamento (24340556304919)
Devolução com aprovação por alçada | T | Tipos de Liberação de Limites - evento 18 (360049307294) | TOP com Exigir Liberação antes da Confirmação e alçada
Venda assistida | T | Config. e Layout da Venda Assistida (4540179213079) | Layout de venda assistida nativo; kiosk/autoatendimento não confirmado
Promoção leve X ganhe | T | Processo de vendas (4904133532823) | Leve X ganhe brinde nativo; 'compre junto' não confirmado
Integração CRM-ERP (cadastros, oportunidades, condições comerciais) (Ploomes) | T | Integração com o ERP Sankhya (42427469505431) | Conector Ploomes-Sankhya sincroniza prospect que vira cliente e condições; outros CRMs não
Funil/pipeline de oportunidades por vendedor, com estágios e motivo de perda (Ploomes) | T | O que é Funil de Vendas ou Pipeline? (42427647484311) | Funil, estágios e motivo de perda documentados no Ploomes; não achado funil nativo no Om
Prazo de tratamento de oportunidade com redistribuição a outro vendedor (Ploomes) | T | Tela de Resumo (42427525888407) | Recurso do CRM Ploomes, não nativo do Om
Listas de follow-up por periodicidade, último contato e orçamento pendente (Ploomes) | T | Tela de Resumo (42427525888407) | Follow-up atendido pelo Ploomes; nativo do Om não evidenciado
Forecast pelo pipeline e gap contra metas (Ploomes) | T | Como acompanhar metas definidas x realizado (37805457866903) | Nativo cobre meta x realizado por vendedor; forecast e gap pelo funil vêm do Ploomes
Leads: captura de formulário web, qualificação/BDR, scoring e nutrição (Ploomes) | T | Integração com ActiveCampaign (42427454572439) | Nativo só importa leads; formulário, qualificação, score e nutrição vêm do Ploomes (cadência no Meetime)
CRM integrado a WhatsApp, ligação, e-mail e LinkedIn (Ploomes) | T | Nova Integração Ploomes <> Meetime (42427511764119) | Canais de comunicação integrados pelo Ploomes; no nativo é gap
CRM com segmentação de clientes, carteira de representantes, status financeiro e reclamações (Ploomes) | P | Integração Ploomes com ERP Sankhya (42427469505431) | Ploomes cobre funil, carteira e Power BI integrados ao ERP; reclamações e pós-venda parciais
App de vendas: pedido offline, cadastro com anexos, geolocalização, histórico/crédito e sugestão de preço (Vidya Force) | T | Dados Offline e Sincronização (42948997480727) | Força de vendas móvel é o Vidya Force (licença à parte), integrado ao processo de vendas
Roteiro de visitas planejado x realizado por geolocalização (Vidya Force) | T | Mapa de Clientes - Visão Geral (42948944174231) | Roteiro e mapa de clientes no Vidya Force
Promotor em campo: levantamento de loja e pesquisa com foto (Vidya Promoter) | T | Vidya Promoter - Guia Básico (42948725280535) | Vidya Promoter cobre levantamento de estoque/preço/concorrente e pesquisas com foto
Pedidos multicanal e conectores de marketplace (listar, precificar, conciliar) (Magis5) | T | Quais sistemas o Magis5 Hub integra (44010277394455) | Marketplaces e canais via Magis5 Hub (contrato próprio)
Marketplaces B2B e e-procurement (Magis5) | P | Quais sistemas o Magis5 Hub integra (44010277394455) | Marketplaces via Magis5 Hub; e-procurement sem evidência

## Suprimentos
Melhor fornecedor no mapa de cotação | T | Cotação (360045113993) | Campos Melhor Fornecedor e Melhor Preço calculados na cotação
E-mail do pedido ao fornecedor com confirmação | T | Portal de Mov. Internas - Outras Opções (360044601194) | Pedido enviado por e-mail automaticamente; confirmação de leitura via CONFIRMAEMAIL
Follow-up de pedidos de compra pendentes | T | Como controlar pedidos de compra pendentes (37615372857751) | Relatório 117 nativo de pedidos pendentes; não precisa dashboard customizado
Conferência de custo NF x pedido | T | Gestão de Compras - Conferência custo NF x pedido (4418771336471) | Vínculo NF x pedido com conferência de custo nativo
Contrato de compra com variação cambial e embarque | C | Fixação de Contratos (14807463929623) | Nativo tem contrato Compra a Fixar (agro); variação cambial e programação de embarque não
E-mail automático na confirmação da nota/requisição | T | E-mails da TOP (360050441933) | TOP dispara e-mail ao confirmar nota ou requisição (ex.: aviso ao fiscal ou almoxarifado)
Alçada de compras por faixa de valor | T | Como exigir aprovação de compras por faixa de valor (Evento 44 e Liberação em Cascata) (39353028744599) | Faixas de valor nativas (Evento 44 + cascata); limite individual por comprador exige regra de negócio
Vínculo NF x pedido de compra (N:N) | T | Como vincular uma Nota Fiscal a um Pedido de Compra (44011910264599) | Várias notas por pedido até a quantidade total, com controle de saldo e bloqueio ao completar
Qualificação, homologação e avaliação periódica de fornecedor (Controle de Qualidade) | R | Controle de Qualidade - Qualificação de Fornecedor (43326564085399) | Qualificação com questionário e resultado Qualificado/Reprovado; consulta a bureau não verificada
Fornecedor com certificações, risco, histórico de entregas e de auditorias/RNC (Controle de Qualidade) | P | Controle de Qualidade - Qualificação de Fornecedor (43326564085399) | Certificados (ISO) com validade e alerta e histórico de RNC existem; risco, entregas e auditoria não evidenciados
Portal do fornecedor (Zydon) | R | sem artigo; decisão comercial 10/12/2026 | Não existe no nativo; oferecido pela Zydon, parceiro homologado

## Manufatura
Versionamento da lista de materiais | T | PROD_E00266 Crie uma nova versão (9372035856663) | Processo produtivo é versionado; alterar MP com OP lançada exige nova versão (PERMITEDITMP/PERMITEDITLSTMP)
Parada de máquina abrindo OS automática | C | Motivos de Parada (360044611614) | Registro de parada com motivo é nativo; abertura automática de ordem de manutenção não
Desmembrar OP em nova OP | C | Botão Roteiro - Processo Produtivo - Nova (360058453293) | Só há transferência parcial no fluxo; dividir a OP gerando outra não é nativo
OP de reprocessamento/reparo | T | Lançamento de uma OP (360044599554) | Tipo Reprocessamento/Reparo nativo; roteiro libera a próxima atividade ao concluir a anterior
Reprocesso com inserção dinâmica de fases | C | Composição do Produto (360050836154) | Reprocesso (produto como MP de si) é nativo; fluxo só de revisão com fases inseridas na hora não
Trava de operador por turno no apontamento | C | Configuração de Atividades (360044601674) | Há multi-turno e executantes, mas sem trava matrícula x horário de trabalho
Inicialização de atividade (imediata, aceite, incondicional) | P | Apontamento de Produção (360045118973) | Inicialização imediata ou por aceite nativa; modo incondicional não
OP única com subprocessos | T | Configuração de Atividades (360044601674) | Processo produtivo com subprocessos embarcados permite uma OP cobrindo todas as etapas
Programação de OPs em Gantt por centro de trabalho | T | Programação das Ordens de Produção baseadas no MPS (360044598374) | Gantt por CT/categoria com data/hora de início e troca de máquina; sequenciamento automático não
Quantidade variável de insumo na composição | T | Configuração de Atividades (360044601674) | Tipo de Quantidade Variável + MRP calculam a necessidade de insumos (ex.: químicos)
Composição por fornecedor para simulação | C | Composição do Produto (360050836154) | Composição é por produto; variantes por fornecedor para simular consumo não são nativas
Pesagem de componentes da receita na balança | C | Pesagem de Produção (OP) (360044594914) | Balança nativa só na pesagem do PA; pesagem dos componentes da receita exige integração
Pesagem de PA descontando embalagem | T | Pesagem de Produção (OP) (360044594914) | Peso líquido desconta embalagem via procedure de pesagem; confirmação aponta MP e PA
Etiqueta sequencial por volume produzido | T | Pesagem de Produção (ID Volume) (360044594774) | ID de volume sequencial com etiqueta e modelo configurável
Indicadores OEE, MTBF e MTTR | T | Dashboard OEE (4405006529047) | OEE, MTBF e MTTR nativos por CT/turno; backlog de ordens via BI
Limites de desvio no apontamento | T | Composição do Produto (360050836154) | Desvio inferior/superior por insumo na composição
Setup/cleanup de máquina | T | Centros de Trabalho (360045118793) | Tempos de setup e cleanup no centro de trabalho
Beneficiamento por terceiros na OP | T | Suporte Produção por Terceiros (360044602854) | Atividade executada por terceiro no processo, com retorno apontado na OP
Subprodutos, sobras e perdas no apontamento | T | Processo Subprodutos por apontamento (9599952077847) | Subproduto por apontamento; perdas com Motivos de Perda (360044611054)
Produção planejado x realizado | T | Planejado x Realizado (21011984332567) | Volume previsto x realizado da produção
Apontamento por peso | T | Apontamento de Produção (360045118973) | Apontamento de peso padrão/fixo com registro do peso real
Numeração de lote do produto acabado | T | Processo Produtivo (360044611314) | Campo Tipo do Nro. Lote define numeração manual ou automática

## Qualidade
Registro e encaminhamento de não conformidade (RNC) às áreas responsáveis, com ações, causa raiz e eficácia (Gestão de Não Conformidade) | R | Controle de Qualidade (43326564085399) | RNC por etapas com processo, responsáveis, ações e eficácia na solução de Controle de Qualidade
Liberação de produto não conforme/reprocesso pelo gestor com justificativa (Gestão de Não Conformidade) | R | Controle de Qualidade - Liberação de Produto (43326564085399) | RNC tem liberação de produto com detalhe da ação
Reclamação de cliente como origem de RNC (Gestão de Não Conformidade) | R | Controle de Qualidade (43326564085399) | RNC aceita origem reclamação de cliente
Workflow de devolução/reclamação com tarefas por área e prazos (Gestão de Não Conformidade) | P | Sankhya Flow (360044595814) | RNC + Flow cobrem tarefas por área; prazos e cobranças exigem modelagem
Plano de ação/CAPA (Gestão de Não Conformidade) | R | Controle de Qualidade (43326564085399) | Ações corretivas na RNC e planos de ação no GPD (Análise de Causa e Efeito, 360044608554)
Plano de ação com envio automático às áreas e comentários de andamento (Gestão de Não Conformidade) | P | Controle de Qualidade (43326564085399) | Plano de ação na RNC existe; envio automático e comentários de status não confirmados
Painel e relatório de não conformidades com filtros (status, ordem de produção) (Gestão de Não Conformidade) | P | Controle de Qualidade - Consulta Não Conformidade (43326564085399) | Consulta de RNC com status existe; indicadores via BI e filtro por OP não confirmados
Gestão de documentos da qualidade (criação, revisão, versão, aprovação, acesso) (Controle de Qualidade) | R | Controle de Qualidade - Gestão de Documentos (43326564085399) | Controle de documentos com versão, revisão, aprovação e validade
Solução de gestão da qualidade integrada ao ERP (Controle de Qualidade) | R | Controle de Qualidade (43326564085399) | Amostras/laudos no ERP; RNC, documentos e fornecedor na solução de Controle de Qualidade
Plano amostral/inspeção no processo produtivo (ciclo de controle de qualidade) | T | Processo Produtivo - aba Ciclo de Controle de Qualidade (360044611314) | Ciclos com coleta de amostra e laudo em etapas do roteiro; vários ciclos por processo
Laudo de laboratório e análises (físico-químicas, microbiológicas) por lote | T | Controle de Laudo de Amostras (360044611114); Controle de qualidade dos produtos em processamento (360045109433) | Laudo registra resultado das características analisáveis; gatilho por evento externo (ex.: troca de máquina) é manual
Plano de inspeção na entrada de materiais | T | Controle de Qualidade dos Materiais (360044596374) | Tipo de amostra por produto; parâmetros CONTRLAUDOAMOST e UTILSTATUSLOTE
Lote recebido bloqueado (quarentena) até liberação do laboratório | T | Controle de Qualidade dos Materiais (360044596374) | Lote fica em quarentena/aguardando aprovação até aprovar a amostra; produto sem status de lote entra liberado
Inspeção vinculada à ordem de produção | T | Controle de Qualidade dos PA's (9222045960087) | Ciclo iniciado pela OP em Operações de Produção; laudos por OP
Produto acabado bloqueado até concluir a inspeção | T | Status de quarentena para aprovado após o laudo (43548067239703) | Atividade "Conclui Ciclo" com "Aprova/Reprova Status do Lote"; produto com lote e Usa Status de Lote
Bloqueio de expedição de lote em quarentena/sem laudo | T | Controle de Qualidade na Saída (360044596954) | TOP com Exigir Laudo pede liberação (evento 45) quando falta laudo aprovado
Especificações técnicas do produto | T | Composição do Produto (360050836154); Processo Produtivo (360044611314) | Ficha técnica e características de qualidade no processo produtivo

## Estoque e WMS
Estoque em poder de terceiros (técnico, cliente) | T | Tipos de Operação - TOP, aba Estoque de Terceiros (360044603114) | Estoque próprio em poder de terceiros controlado pela TOP e por local
Saldo por vários controles adicionais ao mesmo tempo | P | Processo de estocagem - Controle Adicional (4418028851863) | Só um controle adicional por produto; ver estoque por embalagem, qualidade, nuance e lote juntos não
Reserva de estoque na requisição interna | T | Tipos de Operação - TOP (360044603114) | Reserva configurada na TOP da requisição e baixada na confirmação
Remessa e retorno de conserto / estoque em terceiros | T | Casos de Uso - Operações de Vendas - Simples Remessa (13462537518743) | Retorno pelo Devolver ligado à remessa baixa estoque em terceiros; aba Estoque de Terceiros da TOP controla saldo
Lançamento por leitura de identificador de volume | C | Central de Compras - Lançar por Cód. de Barra (360044593974) | Lança item por código de barras do produto; por ID de volume com vínculo ao volume não
Controle por cor, tamanho, lote e validade | T | Controles Adicionais de Estoque (32476617768727) | Controles adicionais de estoque cobrem cor/tamanho e lote/validade sem customização
Endereço com dimensões e bloqueio | T | Endereço de Armazenamento (360045120313) | Peso, volume, altura/largura e bloqueio de endereço (WMSDESCONESTBLQ)
Unitização (UMA) e pulmão/picking | T | Movimentação por Unitizador (UMA) (9813125446295) | Unitização por UMA e transferência pulmão/picking
Controle de volumes e etiquetas | T | Registro Detalhado de Volumes (360044602034) | Volumes, conteúdo e etiqueta por volume (WMS - Registro de Volumes 360044602114)
Cross-docking | T | Triagem no Crossdocking (360044594754) | Cross-docking nativo no WMS
Portaria e chegada de caminhões | T | Controle de Portaria (360050373853) | Portaria com registro de veículos
Ressuprimento automático | T | Ressuprimento Preventivo (360045120193) | Tarefas de reabastecimento geradas automaticamente
Conferência de saída (check-out) | T | Registro de Conferência de Saída (24762476835863) | Conferência de saída nativa
Romaneio de separação | T | Como gerar um romaneio de separação? (44012063482519) | Romaneio de separação nativo; mapa de separação por ordem de carga
Tarefas WMS permitidas por usuário | T | Ebook Setup WMS (6570549224343) | Tela Configurações por usuário define as tarefas que cada um executa
Alerta de vencimento (shelf life) | P | Ebook Setup WMS (6570549224343) | Validade e shelf life mínimo controlados e bloqueiam entrada; alerta automático de vencimento não evidenciado
Picking integrado a transportadora | P | Ebook Setup WMS (6570549224343) | Picking/conferência nativos no WMS; integração com transportadora não evidenciada
Endereçamento dinâmico por regra de alocação (WMS) | T | Configuração de Armazenagem (360044613234) | Regras (algoritmos) por produto/grupo geram as tarefas de armazenagem; sem regra satisfeita vai para endereço indefinido; exige o WMS

## Logística
Pesagem com tolerância de diferença e tara composta | C | Pesagem (360044595054) | Peso líquido e tara manual nativos; alerta de diferença acima da tolerância e tara calculada não
Integração com balança (Toledo) | T | Manual de balanças no sistema Sankhya (360044527393) | Toledo listada entre as balanças integradas via Web Connection
Sugestão da melhor transportadora por tabela de frete | T | Processo de distribuição (6039125846807) | Tabela de frete por transportadora sugere a de melhor preço; importação da tabela por arquivo não evidenciada
Pagamento de frete | T | Pagamento de Frete por O.C. (360044612674) | Rotina nativa de pagamento de frete por ordem de carga
Relatório de averbação de frete | C | Lançamento do CT-e - Aba Seguros (360044599314) | Dados de seguro existem no CT-e/MDF-e; relatório de averbação no leiaute da seguradora não
Status do romaneio de carga | C | Formação de Carga (360044612274) | Formação de carga nativa, mas sem status próprio de romaneio (reservado, liberado)
Formação de carga com mapa e sequência | T | Formação de Carga - botão Mapa (360044612274) | Sequência de entregas (da visita do vendedor), mapa e km na formação de carga; otimização de rota segue P
Ordem de carga e acerto | T | Processo de distribuição (4417872704407) | Ordem de carga, romaneio com títulos e acerto no retorno das entregas
Frete de veículo próprio/agregado | T | Veículos - Fórmula p/ cálculo de Frete (360045111533) | Frete calculado por fórmula no cadastro do veículo
Rateio de frete com vários documentos | T | Portal de Compras - Botão Outras Opções (360044598054) | Rateio do frete por valor, peso ou volume entre as notas
Rastreamento de entregas e NF por transportadora (EDI OCORREN, SSW, webservice, rastreador) (TMS) | T | [TMS] Acompanhamento de Entregas (44013225117975) | TMS/Tracking recebe ocorrências por EDI, SSW, webservice e rastreador; sem TMS seria customização
Gestão de ocorrências de transporte (avaria, extravio, sinistro, recusa) (TMS) | T | Call Center TMS - Ocorrências (41171320032791) | TMS registra avaria, sinistro, roubo e recusa com reembolso e CT-e complementar
Cotação de frete on-line com transportadoras (TMS) | T | [TMS] Cotação Spot (44012569029143) | Cotação spot com resposta das transportadoras e valor máximo; frete internacional não evidenciado
Auditoria do CT-e contra a tabela de frete (TMS) | T | [TMS] Tela de Auditoria de Fretes (44011162924567) | Compara calculado x realizado do CT-e, com alçada para divergência
Tabelas de frete de terceiros (km, m³, peso cubado, faixa, GRIS, pedágio) (TMS) | T | [TMS] Cadastro de tabela de fretes via tela do sistema (44010986010391) | Cadastro de tabela de frete de terceiros no TMS
Agendamento de entrega (TMS) | T | [TMS] Agendamento de Entrega pelo portal do transportador (4013161957143) | Agendamento pelo portal do transportador no TMS
Alçada de aprovação de contratação/pagamento de frete (TMS) | T | [TMS] Como configurar a alçada de aprovação (44011205437975) | Faixa por valor ou % do frete, níveis hierárquicos, aprovação por link no e-mail
Cadastro de veículos, motoristas e rotas | T | Gestão de frotas (25999104939031); Processo de distribuição (4913922911255) | Veículo e composição cavalo/carreta na Gestão de Frotas; motorista é parceiro tipo Motorista vinculado à ordem de carga

## Manutenção
Frota: plano preventivo e OS automática | T | Gestão de frotas (25999104939031) | Plano por veículo gera OS automática; corretiva, checklist pré/pós-viagem e cavalo/carreta
Controle de pneus | T | Movimentação de Pneus (40501597618199) | Posição, rodízio e histórico; KM acumulado (40476707180951)
Multas de frota | T | Cadastro de Tipos de Autuações (Multas) (34051512198935) | Autuações/multas cadastradas na gestão de frotas
Rateio de despesas por veículo | T | Rateio por Veículos (360044601174) | Impostos e despesas rateados por veículo

## Pessoas
Integração contábil da folha e provisões | T | Como fazer a integração contábil da provisão de férias e 13º (42228740888727) | Folha e provisões de férias/13º contabilizadas no Pessoal+
Folha direto no financeiro | T | Ebook Pessoal+ 4.8 Integração Financeira da Folha (9165821732119) | Líquido da folha vai direto ao financeiro, dispensando relação bancária externa para conferência
Aprovação de alteração salarial | T | Alteração de Cargos e Salários: como solicitar (44211092450967) | Requisição do líder ou DP passa por aprovação antes de refletir na folha
Folha de intermitente | T | Entendendo o cálculo de Intermitente (35282792688023) | Intermitente e guias nativos; autônomo não verificado
Alocação de pessoal por projeto | P | Rateios da Folha de Pagamento (7092297445911) | Rateio da folha por CR/projeto; alocação independente da estrutura de CR não
Alerta de férias acumuladas | P | Audita+ Auditoria de inconsistências da Folha e do eSocial (41658641524503) | Alerta de férias a vencer com janela fixa de 60 dias, não parametrizável
Dissídio retroativo e folha complementar | T | Como calcular o dissídio (40279701222935) | Diferença retroativa de convenção e folha complementar nativas
Folha de autônomos (RPA) | T | Como calcular a folha de autônomos (43529821213335) | Cálculo de RPA nativo
Seguro-desemprego, DIRF e RAIS | T | Como gerar o arquivo do Seguro-Desemprego (7080813239831) | Gerados no Gerenciador de Folhas; DIRF 360046692113, RAIS 5251983093783 (hoje via eSocial)
Requisição de pessoal com aprovação | T | Requisições: visão geral (360059085273) | Requisição de vaga aprovada por grupo de decisores com alçada
Indicadores de recrutamento | T | 02. Benefícios do ATS (44009502458775) | Prazo médio de contratação e funil; custo por vaga não confirmado
Métodos de avaliação de desempenho | T | 03. Benefícios da Avaliação de Desempenho (44009377431447) | Autoavaliação, gestor e pares; 180°/Up-Down não detalhados
Leitura de atestado/ASO por IA com conferência humana | P | Como lançar uma dispensa/atestado - IA (42427229767959) | IA lê atestado anexado (CRM, CID, período) com conferência do RH; leitura de ASO sem evidência
Ponto eletrônico integrado (Pontotel) | T | Integração de Empresas Sankhya x Empregadores Pontotel (34891901568919) | Integração pelo Gateway com o Pessoal+; Pontotel é empresa adquirida, tratar como nativo

## Comércio exterior
Geração de LI/DI integrada ao Siscomex | N | Importar dados da DI-Declaração da Importação via XML - Nota de Nacionalização (360043796574) | Só importa XML da DI na nota de nacionalização (IMPTAGDINOTNAC); não gera LI/DI no Siscomex
Exportação e drawback | P | O que é um SOP? Veja a lista com todos os packs (24162386912151) | Exportação coberta via pack (SOP); drawback sem evidência documentada
Follow-up de importação com etapas e alertas | T | Manual da rotina Follow-Up de Importação (26790340625687) | Etapas com datas previstas x realizadas por pedido; alertas de vencimento por IMP_NOTIAVENC/IMP_NOTIVENC

## Projetos e serviços
Projeto com tarefas/WBS: orçado, realizado e relatórios por projeto, subprojeto e tarefa (Dhara Gestão de Projetos) | T | Manual Dhara Gestão de Projetos (42950870156567) | Nativo tem projeto em até 4 níveis (MASCPROJETO) sem tarefas; etapas e tarefas vêm do Dhara
PMO de projetos técnicos: cronograma, previsto x realizado e painel de status das instalações (Dhara Gestão de Projetos) | T | Manual Dhara Gestão de Projetos (42950870156567) | Cronograma, acompanhamento e painel/Kanban de status vêm do Dhara; Gantt não documentado
Modelos de projeto por tipo/complexidade com alçada de aprovação (Dhara Gestão de Projetos) | T | Manual Dhara Gestão de Projetos (42950870156567) | Modelos de projeto com alçada de aprovação são recurso do Dhara
BOM de projeto com preço, consulta de estoque e solicitação de compra (Dhara Gestão de Projetos) | T | Manual Dhara Gestão de Projetos (42950870156567) | Dhara monta BOM do escopo técnico, calcula preço, consulta estoque e gera solicitação de compra pelas etapas
Laudos técnicos e documentos vinculados a projeto (Dhara Gestão de Projetos) | T | Manual Dhara Gestão de Projetos (42950870156567) | Repositório de laudos por projeto/ativo no Dhara; nativo só tem anexos genéricos
Field service: agenda e despacho de técnicos, offline, preventiva em equipamento do cliente e vistoria com fotos (Dhara) | T | Configuração App Ordem de Serviço (360045112533) | OS e Sankhya Tasks cobrem parte; despacho por local/janela, offline, preventiva no cliente e vistoria vêm do app Dhara
OS com início/fim e execução em vários dias (Dhara) | T | Lançamento de OS (360044604414) | Nativo tem Dt/Hr Limite; início/fim com intervalo em vários dias vem do Dhara
Item composto (serviço + mão de obra + produto + km) para precificação (Dhara Precificação) | T | Manual Dhara Precificação (42950890639511) | Composição para precificação documentada na solução Dhara, não no ERP base
Contratos com previsão de execução e medição para pagamento (Dhara Contratos) | P | Manual Dhara Contratos (42950885649687) | Dhara Contratos cobre o contrato; medição para pagamento exige customização
Não conformidade vinculada a projeto, com causa raiz e CAPA (Dhara Gestão de Projetos) | P | Manual Dhara Gestão de Projetos (42950870156567) | Apontamento de qualidade por projeto no Dhara; CAPA estruturada é gap
KPIs de pós-venda/CS (tempo e custo por instalação, NPS, reclamações) (Dhara) | P | Manual Dhara Gestão de Projetos (42950870156567) | Dados vêm do Dhara, mas não há relatório pronto: exige montar no BI

## Atendimento
Mensageria e telefonia: WhatsApp, SMS, URA e régua de cobrança por SMS/WhatsApp (Neppo) | T | Bot de voz em grupo de atendimento (42430174979479) | URA, WhatsApp e SMS via Neppo (contrato próprio); régua de cobrança nativa usa a integração
Chat de atendimento ao vivo no site/portal integrado ao CRM (Neppo) | T | Neppo Chat API - Session User (42430301114775) | Chat via Neppo
Tickets atribuídos a equipes com escalonamento e prioridade (Neppo) | T | Pesquisar tickets (42429510389911) | Gestão de tickets via Neppo
Campanhas multicanal (e-mail, SMS, call center, redes sociais) (Neppo) | T | Central de Campanhas (42430126738839) | Central de Campanhas; número ilimitado de campanhas não verificado
Pesquisa de satisfação NPS/CSAT (Neppo (Studio CX)) | T | Pesquisa de Satisfação no Studio CX (42430450334871) | NPS/CSAT no Studio CX

## E-commerce
Loja B2B: catálogo (categorias multinível, tags, marcas) e banners via admin (Zydon) | R | Cadastro de Categorias (42951322564631) | Categorias, tags, marcas e banners no admin da Zydon; segmentação/UTM e páginas por TAG não confirmadas
Loja B2B: frete e múltiplos gateways de pagamento (Zydon) | R | Cadastro do Gateway de Pagamento (42951341564183) | Zydon aceita múltiplos gateways e configura pagamentos e frete
Loja B2B com acesso restrito a clientes autorizados (Zydon) | R | Configurações - Acessos (42951181103895) | Acesso restrito e solicitação de acesso pela loja
Multilojas na mesma instância (Zydon) | R | Múltiplos Portais (42951084500759) | Múltiplos portais na mesma conta; criação pelo time Zydon não é limite funcional

## BI e Analytics
Conexão com ferramentas de BI externas | T | Analytics: conecte os dados às ferramentas de BI (42427281081623) | Dados consumíveis por Power BI, Tableau, Qlik
Tipos de gráfico do Construtor de BI | T | Construtor de Componentes de BI (360044605354) | Linha, barras, colunas, pizza, velocímetro, bolha, dispersão; radar e funil não constam
Dashboard com banco externo e CSV | T | Preparar Dados - Analytics Studio (28078696820375) | Analytics Studio aceita CSV/fontes externas; Construtor de BI acessa banco externo
Histórico de consulta de dashboards por usuário | T | Log de Acessos (360045110353) | Relatório Telas Acessadas registra cada tela/dashboard aberto por usuário
Relatório multi-CNPJ individual ou consolidado | T | Consolidador de Dados (360044601994) | Extrai dados de vários CNPJs separados ou consolidados para relatórios
Disparo de e-mail por evento (confirmação) | T | Gestão de Compras (4418771336471) | E-mail automático na confirmação configurado na TOP; exemplo documentado é de compras

## Tecnologia
Mascaramento de dados sensíveis | T | Dicionário de Dados - Botão Proteção de Dados (360044597294) | Mascaramento por classificação de campo, grupo e usuário (PROTDADOSAVANC); pseudonimiza na exibição
SSO com Google/Microsoft | T | Como realizar login exclusivo com SSO (SAML) (32985191226647) | SSO SAML e LDAP/AD nativos; OpenID não confirmado
Monitorar e derrubar sessões | T | Administração do Servidor - Gerenciar Sessões (360045107833) | Gerenciador de Sessões lista logados; bloqueio no cadastro do usuário; delegação de permissão não verificada
Acesso ao banco de dados em SaaS | T | Configuração de acesso ao Banco de Dados para clientes SaaS (27875057266327) | Acesso estruturado ao banco do cliente SaaS via VPN
Agendamento de relatórios por e-mail | T | Relatórios Formatados - agendamento (360044597694) | Agendamento nativo com envio por e-mail e destinatários definidos por query
Migração de dados de legado | T | Importador de Dados (5874837664023) | Importador de Dados (parâmetro IMPDADOS) é ferramenta; migração completa é serviço de implantação
GED com versionamento e revisão periódica | P | Configurações que impactam no Anexo de Arquivos (26519455595543) | Anexos e repositório existem; versionamento com acionamento periódico do dono do documento não
Anexos com data de expiração | T | Projetos - aba Anexos (360044604394) | Anexo com data de expiração é recurso das telas (certidões, balanços); evidência no cadastro de parceiro não localizada
Workflow BPM (Sankhya Flow) | T | Sankhya Flow (360044595814) | BPMN 2.0 com tarefas, aprovação por níveis, anexos e histórico; não marcar como customização
Campos e tabelas adicionais | T | Dicionário de Dados (360044597294) | Campos e tabelas customizados criados pelo dicionário, sem desenvolvimento
Log de alterações por usuário | T | Auditoria de Modificações (1500003568962) | Registra usuário, data/hora, chave e tipo da alteração nas tabelas mapeadas
Alerta agendado por consulta | T | Ações Agendadas (360045110653) | Ação agendada com consulta dispara alerta (ex.: requisição aberta há 24h)
Atualização de versão pelo cliente | T | Atualização do Sankhya Om via WPM (21238784689943) | On-premises atualiza pelo WPM; em SaaS a atualização é por chamado
Webhooks | P | Webhooks (42429278642967) | Webhooks documentados só em Omnichannel/Portal B2B, não no ERP
Gerenciador de integrações com divergências | P | Central de integrações – Opção Integrar com Produtos Sankhya (35172836565783) | Central cobre só produtos do grupo; não monitora integrações de terceiros
Ordem e rótulo de campos pelo usuário | T | Configuração da Tela (360044597134) | Usuário reordena e renomeia campos por configuração, sem código
Dicionário de dados e SDK oficial | T | Sankhya Developer (5094597814679) | SDK e documentação em PT-BR; dicionário de dados nativo (360044597294)
Aprovação de liberações por app | T | Sankhya OK (360045229434) | App aprova liberações do ERP
Trilha de auditoria de importação | T | Importador de Dados (5874837664023) | Registra data, arquivo processado e evento de cada importação
Assistente de IA (BIA) integrado aos módulos do ERP e via API | R | BIA (Business Intelligence Assistant) no Sankhya ERP (30472656523287) | BIA atua no ERP e há agentes por processo (Sugestão de Vendas, 40743793099543); integração externa via API
Assistente treinado com base de conhecimento da empresa (IA (BIA Studio)) | R | Agentes de base de conhecimento (BIA Studio) (36150847896215) | BIA Studio usa documentos do cliente como base de conhecimento
Treinar ou ajustar modelos de IA com dados do cliente | P | Agentes de base de conhecimento (BIA Studio) (36150847896215) | BIA Studio consulta documentos do cliente, mas não treina nem ajusta modelos
Resultados de IA em dashboards do ERP | R | Analytics AI: transforme dados em decisões (25640296222231) | Analytics AI expõe análises nos dashboards
IA generativa e ML embarcados em atendimento, supply chain e finanças | P | Bia Compose (38955786766103) | IA generativa existe (BIA); ML em supply chain e finanças não documentado
Portal de políticas com aviso de alteração aos usuários (IA (BIA Studio)) | P | Agentes de base de conhecimento (BIA Studio) (36150847896215) | BIA Studio centraliza documentos para consulta, mas não registra nem notifica alteração

## Outros
Contratos de grãos a fixar e fixados | T | Contratos de Armazéns de Grãos (Comercialização) (360044595254) | Compra a fixar/fixada com rotina de Fixação (14807463929623); venda a fixar não consta. Exige opcional 30935
Transferência de propriedade de grãos | T | Transferência de Propriedade (360054145694) | Transferência de saldo entre contratos de armazenagem/comercialização; Dev. Armazenagem > Ent. Compra exige opcional 30935
Quebras, umidade, complemento e devolução de grãos | T | Contratos de Armazéns de Grãos (aba Quebras) (360044595254) | Quebras/umidade e TOPs de complemento e devolução de valor nativos; reflexo no frete não verificado
Ciclo de status de contrato e jornada guiada | C | Sankhya Flow (360044595814) | Status, responsáveis, checklist e aprovação com anexos exigem modelagem de processo no Flow e campos adicionais
Projetos: orçamento e custo x receita | T | Como criar e gerenciar um orçamento de projeto (42428247677719) | Orçamento por projeto; resultado no Sintético por Projeto (360044606194)
Equipe alocada por projeto | T | Como inserir equipe na FAP (7266607288983) | Equipe vinculada na FAP do projeto
Agenda de recursos para OS | T | Como utilizar a Agenda de Recursos (7271408961559) | OS com data prevista e agenda por funcionário
Validação cadastral na Receita/SEFAZ | T | Importação e Atualização do Cadastro de Parceiros utilizando dados da SEFAZ e ReceitaWS (360044610034) | ReceitaWS embutido no cadastro, sem software à parte; parceiro não habilitado bloqueia (360044615413)
Bloqueio de CPF/CNPJ duplicado | T | Cadastro de Parceiros (360044594494) | Parâmetro ACEITACGCREPET controla duplicidade; demais regras de qualidade de cadastro não verificadas

## Sem artigo na Central (não virar T por suposição; classificar P e "validar em demonstração")
- **Contábil:** lançamento recorrente programado, despesa antecipada por competência, período de
  ajuste de encerramento, aprovação de lançamento manual por segundo usuário, prova de
  limite mínimo de níveis do plano de contas.
- **Fiscal:** agenda de obrigações acessórias, controle de compensação e restituição de tributos.
- **Patrimônio:** valor mínimo para imobilizar, suspensão de depreciação, estorno de
  baixa, garantia/seguro/comodato do bem, impairment e reversão, agregar/desagregar valor (só
  vinculação e desmembramento documentados), lista cega de inventário.
- **Terceiro setor:** fundação de apoio, fonte de recurso, recurso de projeto em passivo,
  prestação de contas ao MP, ITG 2002 — nada documentado; maior gap em RFP de fundação.

## Ebooks (Ebook | id | cobre)
Gestão Patrimonial | 11222933757079 | bens agregados e componentes, métodos de depreciação, inventário, transferência, desmembramento
Gestão Fiscal | 6331356477463 | obrigações e apurações
Gestão Contábil | 6422445057943 | plano de contas, encerramento, demonstrativos
