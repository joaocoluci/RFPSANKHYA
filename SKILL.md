---
name: rfp-preenchimento
description: >
  Preenche RFP/RFI de seleção de ERP respondendo o grau de atendimento do Sankhya (Total /
  Parcial / Não Atende) e a justificativa de cada requisito, em planilhas Excel ou documentos
  Word, com layout variável. Acionar para "preencher a RFP", "responder RFP", "matriz de
  requisitos do cliente", "checklist de aderência", "questionário de seleção de ERP",
  "responder o edital de ERP", ou quando o usuário apontar uma pasta/arquivo de RFP.
  Só quando o usuário pedir, indica também o PACK Sankhya (nº, nome, horas, dependência) de
  cada requisito — "qual pack", "incluir os packs", "composição de packs".
  Não usar para escopo de customização, orçamento de horas ou backlog.
---

# Preenchimento de RFP

Sempre via `scripts/rfp.py`. Nunca abrir a planilha/documento (Read, openpyxl) nem a saída para
conferir: o script extrai só o pendente, aplica preservando validações e formatação e reporta
contagem, faltantes e riscos. Original intocado; saída `<nome> - RESPOSTA SANKHYA.<ext>`.

## Fluxo

```bash
python ~/.claude/skills/rfp-preenchimento/scripts/atualizar.py   # git pull, no máx. 1x a cada 12h
P=~/.claude/skills/rfp-preenchimento/scripts/rfp.py
python $P scan    "<arquivo>"                      # blocos, rótulos e classe de cada um, campos Fornecedor/Data
python $P extract "<arquivo>" --todas              # MAPA, ROTULOS e só os pendentes
python $P apply   "<arquivo>" auto.tsv resp.tsv --todas --fornecedor "Sankhya"
python $P cache   "<arquivo>" resp.tsv --todas     # só após validar; grava em cache/local.tsv
```

0. `atualizar.py` primeiro. `SKILL ATUALIZADO` → reler este arquivo. `PULADO` → seguir com a versão
   local e citar o aviso no relato.
1. `scan`. Mais de um bloco com `ROTULOS` (aba por módulo) → `--todas` em extract/apply/cache e chave
   `Aba!id` no `resp.tsv` (id sem aba só vale se existir numa aba só). Um bloco → sem flag, ou `--map`.
   `extract` grava `auto.tsv` (respostas do cache) e imprime `MAPA` por bloco e `id|prioridade|requisito`
   dos pendentes (id sem `Aba!`; a aba está no `MAPA`). `ROTULOS` só reaparece quando muda.
   `[DESC]` = pergunta descritiva (só a justificativa é gravada). `|| atual=...` = resposta já existente:
   revisar, não confiar. Escala de códigos (`N/C/P/D/X`, `N,P,C,I`) vem da legenda do arquivo.
2. Classificar os pendentes (ver **Consulta à base**).
3. `resp.tsv` num único Write: `id⇥T|P|C|R|N⇥justificativa`. 4º campo (pack) só se o usuário pedir.
4. `apply`: imprime contagem, sem resposta e **Obrigatórios que não ficaram Total** (risco de
   desclassificação). `--fornecedor` preenche Fornecedor/Data quando `scan` mostra `CAMPOS`. RFP já
   preenchida → `--out "<nome> v2.xlsx"`; só os ids do `resp.tsv` mudam.
5. `cache` só depois da validação do usuário. Grava em `cache/local.tsv` (desta máquina, fora do
   git); `extract` lê o local e o compartilhado `cache/respostas.tsv` (local tem prioridade).
6. Relatar: caminho gerado, contagem T/P/N por módulo quando útil, alerta de risco.

## Consulta à base (ordem e limites)

**Nunca ler inteiras** as references grandes (`central-ajuda-artigos.md`, `melhores-praticas-book.md`,
`packs-sankhya.md`, `minutas-contratuais.md`): `Grep -i -n` por 1–3 palavras-chave do requisito e usar
só as linhas achadas (contexto extra: Read com offset/limit). `sankhya-cobertura.md` é curto: ler
inteiro uma vez por RFP.

1. **Agrupar por tema antes de buscar.** Requisitos repetidos ou equivalentes (mesmo recurso em abas/
   textos diferentes) recebem uma só consulta e a mesma classe; adaptar só a justificativa.
2. `sankhya-cobertura.md` (classe por domínio + regra de portfólio/parceiro) e `Grep` em
   `central-ajuda-artigos.md` (artigos já validados, com id, classe e limite; seção "Sem artigo").
   Entrada achada com a mesma exigência → usar sem novo RAG.
3. Contrato, SLA/disponibilidade, versões, rescisão/devolução de dados, LGPD, limites de API,
   implantação, infraestrutura on-premises → `Grep` em `minutas-contratuais.md` (o que não está lá
   não pode ser prometido). Tela/relatório de evidência de um processo → `Grep` em
   `melhores-praticas-book.md`.
4. RAG para: tema que a base não resolve, **todo N, todo C e todo R** antes de gravar (erro mais comum
   é negar recurso nativo) e qualquer classe vinda de relatório externo. MCP `sankhya-rag`:
   `buscar_help` (limite 3) primeiro; `buscar_conhecimento` só se precisar de Melhores Práticas/parâmetro.
   Disparar as buscas de temas diferentes em paralelo, na mesma resposta. **Máx. 2 buscas por tema.**
   Sem MCP: `python "$HOME/Documents/SATORI/DOCUMENTACAO/RAG/busca.py" "<tema>" --limite 3` (ou
   `$RFP_RAG`). Sem RAG: ajuda.sankhya.com.br com o usuário logado. Sem base nenhuma: avisar no relato e
   marcar revisão por especialista como obrigatória.
5. Help descreve o recurso → T, citando a tela/rotina do artigo. Nada encontrado não vira T por suposição.

## Classificação

- **T (Total)**: nativo ou parametrização padrão, sem desenvolvimento.
- **P (Parcial)**: existe com limitação, cobre parte, ou depende de customização, integração, módulo
  adicional ou produto complementar. Resposta certa quando há caminho viável.
- **C (Customizado)**: só com desenvolvimento (addon, módulo Java, tela/campo adicional). Sem essa
  opção na RFP o script grava o rótulo de Parcial.
- **R (Parceiro)**: produto de terceiro integrado; nomear o parceiro. Sem opção própria vira Parcial.
- **N (Não Atende)**: não existe e não compensa customizar (fora do escopo, depende de dado/sistema
  de terceiro). Usar sem medo: inflar Parcial derruba a credibilidade da resposta inteira.

Rótulos da RFP são mapeados **pelo significado** (atende/parcial/custom/parceiro/não), nunca pela
posição (ex.: `1- Atende … 5- Não atende`). Conferir `ROTULOS T=… | N=…` do scan; errado ou ausente →
`--rotulos "T=<opção>|P=<opção>|N=<opção>"` (opções exatas da lista; C/R se houver) no extract/apply. Sem opção de Parcial, C/R caem nela; classe sem
opção equivalente aparece como `(sem opcao)` (ex.: Pass/Fail não tem P; "Em desenvolvimento" é roadmap,
não C) e o `apply` **recusa** esses itens (`RECUSADOS ...`, nada gravado). Decidir com o usuário e rodar
com `--rotulos "T=<opção>|P=<opção>|N=<opção>"` usando só opções da lista (fora dela o script para).

Produtos do ecossistema (Ploomes, Dhara, TMS, Pontotel, Zydon, Controle de Qualidade etc.): a classe
segue a **regra de portfólio x parceiro** de `sankhya-cobertura.md` (portfólio/adquirida → T com
contratação à parte; parceiro homologado → R).

Justificativa **obrigatória em todo item**, inclusive T (citar tela/rotina nativa). 1–2 frases, até
~220 caracteres: *"<o que é nativo>. <o que falta e qual customização/integração cobre>."* Sem repetir o
requisito, sem prometer prazo, sem nome de cliente, oportunidade ou pessoa.
- C: dizer o que seria desenvolvido e "esforço estimado na proposta técnica" (sem inventar horas).
- **[DESC]**: a justificativa é a resposta (até ~450 caracteres). T quando afirma a capacidade;
  informação recusada/inexistente (roadmap confidencial, certificação ausente) → P ou N, nunca T.
- Classe e texto não podem se contradizer ("Atende" + "não existe nativo" é erro).

### Erros recorrentes (revisão de 9 RFPs contra o RAG, 10/12/2026)

1. **C/R/N para recurso nativo** (dominante): Metas e Orçamentos, Sankhya Flow, MRP, OEE, DDA/EDI
   bancário, alerta de vigência de contrato, WMS, Relatório Formatado agendado, controle de qualidade
   (amostra/laudo/lote).
2. **T com justificativa que admite desenvolvimento** ("campo adicional", "evento", "criar relatório/
   tela", "montável no BI"). Indicador que só sai montando BI → P (ou C).
3. **Produto do ecossistema sem a regra de portfólio/parceiro.**
4. **Integração externa marcada T só porque existe API.** Processo que roda fora do Sankhya → N (ou R).
5. **Recurso inventado ou descontinuado**: IFRS 16 nativo (só AVP de títulos e depreciação), Serasa
   (descontinuado em 11/2024), MFA em ação crítica (2FA só no login), níveis ilimitados de projeto/CR
   (máscara: máx. 4 níveis, travada após cadastro).
6. **Classe aplicada em bloco** e **itens equivalentes com classes diferentes**. Revisar por tema.
7. **Justificativa deslocada/copiada** de outro item, ou vazia quando a RFP pede listar formatos/relatórios.

## Indicação de PACK

**Só quando o usuário pedir** ("incluir os packs", "qual pack atende"). Sem pedido: não ler a base,
não criar coluna, não citar pack — se a RFP tiver campo de módulo/produto, perguntar ao usuário.

Base `references/packs-sankhya.md`: ler só o trecho "Como usar" + "Mapa requisito típico → pack"
(Read com limit até a linha `## Catálogo completo`); o catálogo, só por `Grep`.
- Pack no **4º campo do `resp.tsv`**, nunca na justificativa. Formato `<nº> <nome>; <nº> <nome>`, com
  o pré-requisito de **Depende de** e `opcional:`/`alternativa:` quando couber.
- Pack do ERP → Total; SOP → Parcial; parceiro → Terceiro/Parcial (exceções no cabeçalho da base).
- Implantação: somar **Horas** dos packs como base, sem customização e migração.
- Setup/MRR são preço de lista: não preencher valor da RFP sem pedido; se pedido, marcar "referência
  de lista, sujeito a validação comercial". Requisito sem pack → não inventar número.

## Layouts fora do padrão

- Colunas detectadas por regex no cabeçalho (ID, Requisito/Descrição, Prioridade, Atendimento/
  Aderência/Resposta, Justificativa/Observação). Sem coluna de justificativa o script cria à direita.
- Rótulos vêm da validação de dados (lista inline `"a,b,c"` ou faixa em outra aba).
- Sem coluna de ID, a chave vira `L<linha>`.
- Vários blocos: `scan`, depois um ciclo por bloco com `--map` (ou `--todas`).
- Word sem tabela (requisitos em prosa): fora do script, tratar com a skill `docx`.

## Manutenção

- Packs: planilha nova de Engenharia de Valor → `python scripts/packs.py "<planilha>"` (regera o
  catálogo, mantém o cabeçalho manual; revisar o mapa se surgirem packs novos).
- Instalar: `git clone https://github.com/joaocoluci/RFPSANKHYA ~/.claude/skills/rfp-preenchimento`
  e `pip install openpyxl python-docx`. O passo 0 atualiza sozinho (`git pull --ff-only`); não
  editar arquivos versionados (alteração local faz o pull ser `PULADO`).
- Cache compartilhado é só leitura. Mantenedor promove o local: revisar `cache/local.tsv` (sem nome de
  cliente), anexar ao `cache/respostas.tsv`, apagar o local, commit e push.
- Repositório público: nada de nome de cliente, oportunidade ou pessoa em references, cache ou commits.
