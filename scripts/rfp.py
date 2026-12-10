# -*- coding: utf-8 -*-
"""Extracao e preenchimento de RFP (xlsx/docx) com o minimo de contexto no modelo.

scan    <arq>                          detecta layout, rotulos (com a classe de cada um) e volume
extract <arq> [--map M|--todas] [--all] imprime SO os requisitos sem resposta no cache
apply   <arq> <resp.tsv...> [--todas]  gera copia preenchida (original intacto)
cache   <arq> <resp.tsv...> [--todas]  incorpora as respostas ao cache reutilizavel

Classes: T Total | P Parcial | C Customizado | R Parceiro | N Nao atende.
C e R so viram rotulo proprio quando a RFP oferece essa opcao; senao caem no rotulo de P.
--todas: processa todas as abas de requisitos, com ou sem lista de validacao (fora abas de instrucao,
legenda e resumo); a chave
vira "Aba!id" (extract imprime o id sem a aba; apply aceita id sem aba quando unico).
Mapa (serializado): "aba|indice!linha_cabecalho:id,req,prio,atend,just[,desc]"
Teste: python test_rfp.py
"""
import argparse
import datetime
import os
import re
import shutil
import sys
import unicodedata
import warnings
import zipfile
from xml.sax.saxutils import unescape

warnings.filterwarnings("ignore")
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

PASTA_CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "cache")
CACHE = os.path.join(PASTA_CACHE, "respostas.tsv")    # compartilhado (versionado): so leitura
CACHE_LOCAL = os.path.join(PASTA_CACHE, "local.tsv")  # desta maquina (fora do git): recebe o comando cache
CLASSES = "TPCRN"
ROTULOS_PADRAO = {"T": "Total", "P": "Parcial", "N": "Não Atende"}
SUFIXO = " - RESPOSTA SANKHYA"
LIMITE_ATUAL = 140   # caracteres da resposta ja existente exibidos no extract

# Papel de cada coluna pelo texto do cabecalho (sem acento, minusculo). Ordem dos papeis = ordem de
# escolha; dentro do papel, padroes do mais forte ao mais fraco. Cada padrao pega a celula mais a esquerda.
PAPEIS = (
    ("atend", (r"\bstatus\b|pass\s*/\s*fail",
               r"aderenc|atendimento|^atende\b|conformidade|situacao|resposta \(|^resposta$")),
    ("prio", (r"prioridade|criticidade|importancia|^obrigat|^peso\b|^class\b",)),   # antes: "Peso do Requisito"
    ("req", (r"requisit|requer|capacidade|funcionalidade|pergunta|necessidade|especifica",
             r"descri|^criterio\b|^item$")),
    ("desc", (r"^descricao|exigid",)),
    ("just", (r"(observ|coment|respost|declara|justific|como o requisito|solucao)\w*.*"
              r"\b(fornecedor|proponente|licitante)",
              r"justificativ|solucao|como o requisito|observa|coment|respost|declara|motivo"
              r"|evidencia|referencia|anex")),
    ("id", (r"^(#|id|sid|n[o°]?\.?( ?(req\w*|item))?|cod(igo)?\.?|item|ref\.?|seq\.?)$",)),
)
MAX_CABECALHO = 80      # celula maior que isso e dado, nao cabecalho
LINHAS_CABECALHO = 60   # cabecalho procurado nas primeiras N linhas
RE_CODIGOS = re.compile(r"\(\s*([A-Z]\+?(?:\s*/\s*[A-Z]\+?)+)\s*\)")   # "Status (N/C/P/D/X)"
RE_BINARIO = re.compile(r"\b(pass)\s*/\s*(fail)\b|\b(sim)\s*/\s*(nao)\b", re.I)
RE_ESCALA = re.compile(r"atend|parcial|\b(nao|sim)\b|custom|parceir|terceir|total|nativ|parametriz|configur"
                       r"|desenvolv|disponi|pass|fail")
RE_DESCRITIVA = re.compile(r"^\W*(descreva|detalhe|quais|qual|como|informe|apresente|explique|liste|indique)\b", re.I)
RE_ABA_APOIO = re.compile(r"instruc|orientac|legenda|resumo|exemplo|glossario|como preencher")
RE_CAMPO = {"fornecedor": re.compile(r"^(fornecedor|empresa|proponente|licitante)\b", re.I),
            "data": re.compile(r"^data\b", re.I)}
STOP = set("""a o e de da do das dos para por com sem em no na nos nas um uma os as ao aos que
ser sao são ter tem the of and com base atraves através partir possibilitando permitindo""".split())


# ---------------------------------------------------------------- utilidades
def norm(texto):
    texto = unicodedata.normalize("NFKD", (texto or "").lower())
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9 ]+", " ", texto)


def sem_acento(texto):
    """Minusculo, sem acento e com espacos colapsados, preservando pontuacao (# / ( ))."""
    texto = unicodedata.normalize("NFKD", (texto or "").lower())
    return " ".join("".join(c for c in texto if not unicodedata.combining(c)).split())


def compacto(valor):
    return "" if valor is None else " ".join(str(valor).split())


def tokens(texto):
    return {p for p in norm(texto).split() if len(p) > 2 and p not in STOP}


def similar(a, b):
    if not a or not b:
        return 0.0
    return len(a & b) / float(len(a | b))


def letra(indice):
    s = ""
    indice += 1
    while indice:
        indice, resto = divmod(indice - 1, 26)
        s = chr(65 + resto) + s
    return s


def prio_curta(valor):
    v = norm(valor)
    if v.startswith("obrig"):
        return "O"
    if v.startswith("desej"):
        return "D"
    if v.startswith("opc"):
        return "Op"
    return (valor or "")[:3]


# ---------------------------------------------------------------- rotulos
def classe_do_rotulo(rotulo):
    """Classifica o rotulo da RFP pelo significado, nao pela posicao na lista."""
    v = norm(rotulo)
    if re.search(r"^em desenvolv|roadmap", v):   # recurso futuro do fornecedor: nao e classe de resposta
        return None
    if re.search(r"\b(nao|no|fail)\b|indispon|inexist", v):
        return "N"
    if "parcial" in v:
        return "P"
    if "custom" in v or "desenvolv" in v or "personaliz" in v:
        return "C"
    if "parceir" in v or "terceir" in v:
        return "R"
    if re.search(r"atend|\bsim\b|\byes\b|total|integral|complet|nativ|padrao|standard|configur|parametriz"
                 r"|disponi|\bpass\b|\bok\b", v):
        return "T"
    return None   # sem significado legivel ('Em analise', '1'): nenhuma classe por posicao


def mapear_rotulos(lista, significados=None):
    """Codigo de classe -> rotulo exato da RFP.

    significados: rotulo -> texto da legenda (escala de codigos N/C/P/D/X); codigo sem legenda e ignorado.
    Sem lista: rotulos padrao. Com lista, so opcoes dela: C/R sem opcao propria caem no rotulo de P
    (Parcial abrange customizacao e parceiro); classe sem equivalente fica de fora e o apply recusa o item.
    """
    if not lista:
        return dict(ROTULOS_PADRAO, C=ROTULOS_PADRAO["P"], R=ROTULOS_PADRAO["P"])
    achados = {}
    for rotulo in lista:
        if significados is not None and rotulo not in significados:
            continue
        texto = rotulo
        if significados is not None:   # so o nome da opcao: "Nativo — sem ... nao" nao pode virar N
            texto = re.split(r"\s[—–-]\s|[(:,]", significados[rotulo])[0]
        classe = classe_do_rotulo(texto)
        if classe:
            achados.setdefault(classe, rotulo.strip())
    if "P" in achados:
        for codigo in "CR":
            achados.setdefault(codigo, achados["P"])
    return achados


def rotulos_explicitos(manual, tabela):
    """--rotulos "T=Atende|P=Parcial|N=Nao atende": classe -> opcao, sem deducao; opcao fora da lista e erro."""
    rot = {c.strip().upper(): v.strip() for c, v in (item.split("=", 1) for item in manual)}
    opcoes = {r.strip() for r in tabela.rotulos}
    fora = [v for v in rot.values() if opcoes and v not in opcoes]
    if fora:
        raise SystemExit("ROTULOS fora da lista da RFP (%s): %s" % (tabela.ref, ", ".join(fora)))
    return rot


def significados_codigos(codigos, linhas):
    """Legenda de cada codigo (N -> 'Nativo ...') buscada no proprio arquivo.

    linhas: listas de textos (linhas de planilha/tabela, ou paragrafo como lista de 1 item).
    Aceita 'N=Nativo | C=...' em qualquer celula, ou linha cuja 1a celula e o codigo e a 2a o significado.
    """
    sig = {}
    for linha in linhas:
        cheias = [compacto(c) for c in linha if compacto(c)]
        for texto in cheias:
            for cod in codigos:
                m = re.search(r"(?:^|[\s|;,(])%s\s*[=:]\s*([^|;\n]+)" % re.escape(cod), texto)
                if m:
                    sig.setdefault(cod, m.group(1).strip())
        if len(cheias) >= 2 and cheias[0] in codigos:
            sig.setdefault(cheias[0], cheias[1])
    return sig


def opcoes_do_cabecalho(texto):
    """Opcoes declaradas no proprio cabecalho: 'Status (N/C/P/D/X)' ou 'Pass/Fail'."""
    m = RE_CODIGOS.search(texto or "")
    if m:
        return [c.strip() for c in m.group(1).split("/") if c.strip()], True
    m = RE_BINARIO.search(sem_acento(texto))
    if m:
        return [g.capitalize() for g in m.groups() if g], False
    return [], False


def valores_faixa(wb, formula):
    if "!" not in formula:   # nome definido (ex.: ADERENCIA -> Legenda!$B$12:$B$14)
        dn = wb.defined_names.get(formula.strip())
        if dn is None:
            return []
        formula = dn.attr_text
    nome, faixa = formula.replace("$", "").split("!")
    vals = [c.value for linha in wb[nome.strip("'")][faixa] for c in linha if c.value]
    return [str(v).strip() for v in vals]


def rotulos_x14(caminho, wb, alvo):
    """Validacao em extensao x14 (lista em outra aba), que o openpyxl nao carrega."""
    try:
        with zipfile.ZipFile(caminho) as z:
            nomes = [n for n in z.namelist() if n.startswith("xl/worksheets/sheet")]
            xml = "".join(z.read(n).decode("utf-8", "ignore") for n in nomes)
        for f1, sqref in re.findall(r"<(?:x14:)?formula1>(?:<xm:f>)?([^<]+).*?sqref>?([^<]*)<", xml, re.S):
            if re.search(r"\b%s\d" % alvo, sqref) and "!" in f1:
                return valores_faixa(wb, f1)
    except Exception:
        pass
    return []


def rotulos_xlsx(caminho, ws, col_atend):
    """Le a lista de valores permitidos na coluna de atendimento (inline ou em faixa)."""
    alvo = letra(col_atend)
    for dv in ws.data_validations.dataValidation:
        formula = dv.formula1 or ""
        if dv.type != "list" or not re.search(r"\b%s\d" % alvo, str(dv.sqref)):
            continue
        if formula.startswith('"'):
            return [v.strip() for v in formula.strip('"').split(",") if v.strip()]
        if formula:
            return valores_faixa(ws.parent, formula)
    return rotulos_x14(caminho, ws.parent, alvo)


# ---------------------------------------------------------------- cache
def ler_cache():
    """Fontes em ordem de prioridade: local primeiro, depois o compartilhado."""
    return [ler_arquivo_cache(CACHE_LOCAL), ler_arquivo_cache(CACHE)]


def ler_arquivo_cache(caminho):
    if not os.path.exists(caminho):
        return []
    itens = []
    with open(caminho, encoding="utf-8") as fp:
        for linha in fp:
            partes = linha.rstrip("\n").split("\t")
            if len(partes) >= 3:
                itens.append((tokens(partes[1]), partes[0], partes[2]))
    return itens


def buscar_cache(fontes, requisito, corte=0.85):
    alvo = tokens(requisito)
    escore = 0.0
    for itens in fontes:
        melhor, escore = None, 0.0
        for chaves, classe, just in itens:
            s = similar(alvo, chaves)
            if s > escore:
                melhor, escore = (classe, just), s
        if escore >= corte:
            return melhor, escore
    return None, escore


# ---------------------------------------------------------------- leitura
class Tabela(object):
    """Bloco de requisitos localizado num arquivo."""

    def __init__(self, ref, cabecalho, colunas, linhas, rotulos):
        self.ref = ref                # nome da aba (xlsx) ou indice da tabela (docx)
        self.cabecalho = cabecalho    # linha do cabecalho (1-based xlsx, 0-based docx)
        self.colunas = colunas        # dict papel -> indice de coluna (0-based)
        self.linhas = linhas          # [(linha, id, requisito, prioridade)]
        self.rotulos = rotulos        # lista crua de opcoes da RFP
        self.significados = None      # rotulo -> legenda, quando a escala e de codigos (N/C/P/D/X)
        self.atuais = {}              # id -> (atendimento, justificativa) ja preenchidos
        self.campos = {}              # "fornecedor"/"data" -> (linha, coluna) a preencher

    def mapa(self):
        fmt = letra if self.ref_xlsx else str
        ordem = ["id", "req", "prio", "atend", "just"] + (["desc"] if "desc" in self.colunas else [])
        cols = ",".join(
            (fmt(self.colunas[p]) + ("*" if p == "just" and self.criar_just else ""))
            if p in self.colunas else "-"
            for p in ordem
        )
        return "%s!%d:%s" % (self.ref, self.cabecalho, cols)

    def escala_de_aderencia(self):
        """Lista de opcoes que e grau de atendimento (nao 'Aberto/Em analise/Resolvido' de controle interno)."""
        textos = list(self.significados.values()) if self.significados else self.rotulos
        return any(RE_ESCALA.search(sem_acento(t)) for t in textos)

    def prefixar_ids(self):
        """Modo --todas: ids se repetem entre abas, entao a chave vira Aba!id."""
        novo = lambda i: "%s!%s" % (self.ref, i)
        self.linhas = [(n, novo(i), r, p) for n, i, r, p in self.linhas]
        self.atuais = {novo(i): v for i, v in self.atuais.items()}


def papeis_do_cabecalho(textos):
    """Papel -> indice pelos padroes de PAPEIS; segundo retorno: papeis achados pelo padrao forte."""
    resposta_rx = {"atend": "|".join(dict(PAPEIS)["atend"]), "just": "|".join(dict(PAPEIS)["just"])}
    achado, forte = {}, set()
    for papel, padroes in PAPEIS:
        for nivel, padrao in enumerate(padroes):
            # requisito nao pode ser resposta: 'Atendimento final do Requisito', 'Descricoes e justificativas'
            veto = None if papel != "req" else \
                resposta_rx["atend"] + r"|\batende\b" + ("|" + resposta_rx["just"] if nivel else "")
            livres = [i for i, t in enumerate(textos) if t and i not in achado.values()
                      and re.search(padrao, t) and not (veto and re.search(veto, t))]
            if livres:   # 'Requisito' antes de 'Ref. requisito': padrao no inicio ganha
                achado[papel] = min(livres, key=lambda i: (not re.match(padrao, textos[i]), i))
                if nivel == 0:
                    forte.add(papel)
                break
    return achado, forte


def detectar_colunas(celulas, dados=()):
    """celulas: textos de uma linha; dados: linhas seguintes. Retorna papel -> indice, ou {} se nao e cabecalho.

    Cabecalho valido: celulas curtas, requisito e resposta (atendimento, ou 'Resposta/Observacoes do
    Fornecedor' em questionario descritivo). Requisito sem cabecalho reconhecivel ('Area: Comercial',
    'Pergunta livre'): a coluna de texto mais longo a esquerda da resposta.
    """
    textos = [sem_acento(t) if t and len(t) <= MAX_CABECALHO else "" for t in celulas]
    achado, forte = papeis_do_cabecalho(textos)
    resposta_forte = "just" in forte or ("atend" in achado and "just" in achado)
    if "req" not in achado and resposta_forte and dados:
        limite = min(achado[p] for p in ("atend", "just") if p in achado)
        tamanho = lambda c: sum(len(l[c]) for l in dados if c < len(l))
        livres = [c for c in range(limite) if c not in achado.values() and tamanho(c)]
        if livres:
            achado["req"] = max(livres, key=tamanho)
    if "req" not in achado or not ("atend" in achado or "just" in forte):
        return {}
    return achado


def melhor_cabecalho(linhas, ate=LINHAS_CABECALHO):
    """(indice da linha, papeis) do primeiro cabecalho valido.

    Linha cujo texto casa requisito e resposta pelos padroes vale sempre. Fora isso (requisito deduzido
    pelo tamanho do texto), acima do cabecalho so cabe titulo ou linha vazia (menos celulas distintas):
    linha de dados que casa com os padroes ('Atende | O produto atende a necessidade') vem depois de outra
    linha cheia.
    """
    distintas = lambda linha: len({c for c in linha if c})
    for i, linha in enumerate(linhas[:ate]):
        textos = [sem_acento(t) if t and len(t) <= MAX_CABECALHO else "" for t in linha]
        papeis, forte = papeis_do_cabecalho(textos)
        pelo_texto = "req" in papeis and ("atend" in papeis or "just" in forte)
        if i and not pelo_texto and distintas(linhas[i - 1]) >= distintas(linha):
            continue
        achado = detectar_colunas(linha, linhas[i + 1:i + 31])
        if achado:
            return i, achado
    return None, {}


def repete_cabecalho(valores, cabecalho, cols):
    """Linha de secao que repete o cabecalho (ex.: 'Experiencia | Resposta do Fornecedor')."""
    return any(p in cols and cols[p] < len(valores) and valores[cols[p]]
               and sem_acento(valores[cols[p]]) == sem_acento(cabecalho[cols[p]]) for p in ("atend", "just"))


def texto_requisito(valores, cols):
    pega = lambda p: valores[cols[p]] if p in cols and cols[p] < len(valores) else ""
    req, desc = pega("req"), pega("desc")
    return req + (" — " + desc if desc and desc != req else "")


def ajustar_mesclado(ws, cab, cols, dados):
    """Cabecalho do requisito mesclado (B6:C6 'Requerimentos'): o texto vai na coluna com mais texto;
    a outra, se tiver valores curtos (1.0, 2.1), e o id."""
    col = cols["req"]
    for faixa in ws.merged_cells.ranges:
        if faixa.min_row <= cab <= faixa.max_row and faixa.min_col <= col + 1 <= faixa.max_col:
            faixa_cols = range(faixa.min_col - 1, faixa.max_col)
            tamanho = {c: sum(len(l[c]) for l in dados if c < len(l)) for c in faixa_cols}
            cols["req"] = max(faixa_cols, key=lambda c: tamanho[c])
            curtas = [c for c in faixa_cols if c != cols["req"] and tamanho[c]
                      and all(len(l[c]) <= 12 for l in dados if c < len(l))]
            if "id" not in cols and curtas:
                cols["id"] = curtas[0]
            return


def campos_cabecalho(grade, ate):
    """Celulas 'Fornecedor:'/'Data:' acima do cabecalho -> celula vazia a direita."""
    campos = {}
    for i, linha in enumerate(grade[:ate - 1]):
        for j, txt in enumerate(linha):
            for nome, rx in RE_CAMPO.items():
                vazia = j + 1 >= len(linha) or not linha[j + 1]
                if nome not in campos and rx.search(txt) and vazia:
                    campos[nome] = (i + 1, j + 1)
    return campos


def ler_linhas(grade, cab, cols, numero):
    """grade: linhas de textos a partir do cabecalho (inclusive). numero(i) -> linha no arquivo."""
    linhas, atuais = [], {}
    for i, valores in enumerate(grade[1:], 1):
        val = lambda p: valores[cols[p]] if p in cols and cols[p] < len(valores) else ""
        req = texto_requisito(valores, cols)
        if not req or ("id" in cols and not val("id")) or repete_cabecalho(valores, grade[0], cols):
            continue
        ident = val("id") or "L%d" % numero(i)
        linhas.append((numero(i), ident, req, val("prio")))
        if val("atend") or val("just"):
            atuais[ident] = (val("atend"), val("just"))
    ids = [l[1] for l in linhas]
    if len(set(ids)) < len(ids):   # id repetido (ex.: 1.0 em cada processo) gravaria na linha errada
        atuais = {"L%d" % n: atuais[i] for n, i, _, _ in linhas if i in atuais}
        linhas = [(n, "L%d" % n, r, p) for n, _, r, p in linhas]
    return linhas, atuais


def montar_tabela(ref, cab, cols, grade, numero, rotulos, legenda):
    """Tabela a partir da grade; rotulos vazios -> opcoes declaradas no cabecalho de atendimento."""
    linhas, atuais = ler_linhas(grade, cab, cols, numero)
    if not linhas:
        return None
    codigos = bool(rotulos) and all(len(r) <= 2 for r in rotulos)   # lista "N,P,C,I" da validacao
    if not rotulos and "atend" in cols:
        rotulos, codigos = opcoes_do_cabecalho(grade[0][cols["atend"]])
    significados = significados_codigos(rotulos, legenda()) if codigos else None
    t = Tabela(ref, cab, cols, linhas, rotulos)
    t.significados, t.atuais = significados, atuais
    return t


def ler_xlsx(caminho, mapa=None):
    import openpyxl
    wb = openpyxl.load_workbook(caminho, data_only=True)
    cache_legenda = []

    def legenda():
        if not cache_legenda:
            for ws in wb.worksheets:
                cache_legenda.extend(ws.iter_rows(max_row=LINHAS_CABECALHO, values_only=True))
        return cache_legenda

    tabelas = []
    for ws in wb.worksheets:
        grade = [[compacto(v) for v in linha] for linha in ws.iter_rows(values_only=True)]
        idx, cols = melhor_cabecalho(grade)
        if idx is None:
            continue
        ajustar_mesclado(ws, idx + 1, cols, grade[idx + 1:idx + 51])
        criar = "just" not in cols
        if criar:   # depois da ultima coluna com cabecalho, para nao gravar por cima de outra
            cols["just"] = max(max(cols.values()), max(i for i, c in enumerate(grade[idx]) if c)) + 1
        rotulos = rotulos_xlsx(caminho, ws, cols["atend"]) if "atend" in cols else []
        t = montar_tabela(ws.title, idx + 1, cols, grade[idx:], lambda i: idx + 1 + i, rotulos, legenda)
        if t:
            t.ref_xlsx, t.criar_just = True, criar
            t.campos = campos_cabecalho(grade, idx + 1)
            tabelas.append(t)
    return tabelas


def ler_docx(caminho, mapa=None):
    import docx
    doc = docx.Document(caminho)
    legenda = lambda: [[c.text for c in r.cells] for tb in doc.tables for r in tb.rows] + \
        [[p.text] for p in doc.paragraphs]
    tabelas = []
    for n, tb in enumerate(doc.tables):
        if len(tb.rows) < 2:
            continue
        grade = [[compacto(c.text) for c in linha.cells] for linha in tb.rows]
        idx, cols = melhor_cabecalho(grade, 5)
        if idx is None:
            continue
        criar = "just" not in cols
        if criar:
            livres = [j for j in range(len(tb.columns)) if j not in cols.values()]
            cols["just"] = livres[-1] if livres else len(tb.columns)
            criar = not livres
        t = montar_tabela(str(n), idx, cols, grade[idx:], lambda i: idx + i, [], legenda)
        if t:
            t.ref_xlsx, t.criar_just = False, criar
            tabelas.append(t)
    return tabelas


def ler(caminho, mapa=None):
    return ler_xlsx(caminho, mapa) if caminho.lower().endswith((".xlsx", ".xlsm")) else ler_docx(caminho, mapa)


# ---------------------------------------------------------------- escrita xlsx
def celula_xml(ref, estilo, texto):
    est = ' s="%s"' % estilo if estilo else ""
    if texto is None:
        return "<c r=\"%s\"%s/>" % (ref, est)
    esc = texto.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return "<c r=\"%s\"%s t=\"inlineStr\"><is><t xml:space=\"preserve\">%s</t></is></c>" % (ref, est, esc)


def estilo_de(linha_xml, col):
    m = re.search(r'<c r="%s\d+"[^>]*?\ss="(\d+)"' % letra(col), linha_xml)
    return m.group(1) if m else None


def gravar_celula(linha_xml, num, col, texto, estilo):
    ref = "%s%d" % (letra(col), num)
    nova = celula_xml(ref, estilo, texto)
    padrao = r'<c r="%s"[^>]*/>|<c r="%s"[^>]*>.*?</c>' % (ref, ref)
    if re.search(padrao, linha_xml, re.S):
        return re.sub(padrao, nova, linha_xml, flags=re.S)
    if linha_xml.endswith("/>"):
        return linha_xml[:-2] + ">" + nova + "</row>"
    return linha_xml.replace("</row>", nova + "</row>")


def ajustar_cols(xml, col, largura=110):
    novo = '<col min="%d" max="%d" width="%d" customWidth="1"/>' % (col + 1, col + 1, largura)
    m = re.search(r"<cols>(.*?)</cols>", xml, re.S)
    if not m:
        return xml.replace("<sheetData>", "<cols>%s</cols><sheetData>" % novo)
    saida, alvo = [], col + 1
    for c in re.findall(r"<col [^>]*/>", m.group(1)):
        lo = int(re.search(r'min="(\d+)"', c).group(1))
        hi = int(re.search(r'max="(\d+)"', c).group(1))
        if lo <= alvo <= hi:
            if lo < alvo:
                saida.append(re.sub(r'max="\d+"', 'max="%d"' % (alvo - 1), c))
            if hi > alvo:
                saida.append(re.sub(r'min="\d+"', 'min="%d"' % (alvo + 1), c))
        else:
            saida.append(c)
    saida.append(novo)
    return xml[:m.start()] + "<cols>" + "".join(saida) + "</cols>" + xml[m.end():]


def arquivo_da_aba(z, nome):
    """Resolve aba -> xml pelo workbook.xml.rels (a ordem das abas nao bate com sheetN.xml)."""
    wbxml = z.read("xl/workbook.xml").decode("utf-8")
    rels = z.read("xl/_rels/workbook.xml.rels").decode("utf-8")
    for tag in re.findall(r"<sheet\b[^>]*>", wbxml):
        if unescape(re.search(r'name="([^"]*)"', tag).group(1), {"&quot;": '"'}) != nome:
            continue
        rid = re.search(r'r:id="([^"]+)"', tag).group(1)
        for rel in re.findall(r"<Relationship\b[^>]*>", rels):
            if 'Id="%s"' % rid in rel:
                alvo = re.search(r'Target="([^"]+)"', rel).group(1).lstrip("/")
                return alvo if alvo.startswith("xl/") else "xl/" + alvo
    raise SystemExit("ERRO aba nao encontrada no pacote: %s" % nome)


def transformar_linha(linha_xml, tabela, respostas, extras, c_pk):
    num = int(re.search(r'<row r="(\d+)"', linha_xml).group(1))
    c_at, c_ju = tabela.colunas.get("atend"), tabela.colunas["just"]
    for linha, col, texto in extras:
        if linha == num:
            linha_xml = gravar_celula(linha_xml, num, col, texto, estilo_de(linha_xml, col))
    if num == tabela.cabecalho:
        est = estilo_de(linha_xml, c_ju if c_at is None else c_at)
        if tabela.criar_just:
            linha_xml = gravar_celula(linha_xml, num, c_ju, "JUSTIFICATIVA / CUSTOMIZAÇÃO NECESSÁRIA", est)
        if c_pk is not None:
            linha_xml = gravar_celula(linha_xml, num, c_pk, "PACKS SANKHYA", est)
        return linha_xml
    ident = tabela.por_linha.get(num)
    if ident not in respostas:
        return linha_xml
    classe, just, packs = respostas[ident]
    est_ju = estilo_de(linha_xml, c_ju) or estilo_de(linha_xml, tabela.colunas.get("req", c_ju))
    if c_at is not None:   # questionario descritivo nao tem coluna de atendimento
        est_at = estilo_de(linha_xml, c_at) or estilo_de(linha_xml, tabela.colunas.get("prio", c_at))
        linha_xml = gravar_celula(linha_xml, num, c_at, tabela.rot[classe], est_at)
        est_ju = est_ju or est_at
    linha_xml = gravar_celula(linha_xml, num, c_ju, just, est_ju)
    if c_pk is not None and packs:
        linha_xml = gravar_celula(linha_xml, num, c_pk, packs, est_ju)
    return linha_xml


def ajustar_aba(xml, tabela, respostas, extras):
    nossas = [r for i, r in respostas.items() if i in tabela.ids]
    c_ju = tabela.colunas["just"]
    c_pk = c_ju + 1 if any(r[2] for r in nossas) else None
    ultima = c_ju if c_pk is None else c_pk
    xml = re.sub(r'\sspans="[^"]*"', "", xml)
    xml = re.sub(r'<dimension ref="([A-Z]+\d+):([A-Z]+)(\d+)"/>',
                 lambda m: '<dimension ref="%s:%s%s"/>' % (
                     m.group(1), max(m.group(2), letra(ultima), key=lambda s: (len(s), s)), m.group(3)), xml)
    if tabela.criar_just:
        xml = ajustar_cols(xml, c_ju)
    if c_pk is not None:
        xml = ajustar_cols(xml, c_pk, 60)
    padrao = r'<row r="\d+"[^>]*/>|<row r="\d+".*?</row>'
    return re.sub(padrao, lambda m: transformar_linha(m.group(0), tabela, respostas, extras, c_pk),
                  xml, flags=re.S)


def aplicar_xlsx(origem, destino, tabelas, respostas, cabecalho):
    with zipfile.ZipFile(origem) as z:
        itens = [(i, z.read(i.filename)) for i in z.infolist()]
        por_arquivo = {arquivo_da_aba(z, t.ref): t for t in tabelas}
    for t in tabelas:
        t.por_linha = {num: ident for num, ident, _, _ in t.linhas}
        t.ids = set(t.por_linha.values())
    with zipfile.ZipFile(destino, "w", zipfile.ZIP_DEFLATED) as saida:
        for info, conteudo in itens:
            t = por_arquivo.get(info.filename)
            if t is not None:
                extras = [t.campos[k] + (v,) for k, v in cabecalho.items() if v and k in t.campos]
                conteudo = ajustar_aba(conteudo.decode("utf-8"), t, respostas, extras).encode("utf-8")
            saida.writestr(info, conteudo)


def aplicar_docx(origem, destino, tabelas, respostas, cabecalho):
    import copy
    import docx
    shutil.copy2(origem, destino)
    doc = docx.Document(destino)

    def escrever(celula, texto, modelo):
        p = celula.paragraphs[0]
        for extra in celula.paragraphs[1:]:   # resposta antiga em varios paragrafos nao pode sobrar
            extra._element.getparent().remove(extra._element)
        for r in list(p.runs):
            r._element.getparent().remove(r._element)
        run = p.add_run(texto)
        if modelo is not None and modelo.runs:
            fonte = modelo.runs[0].font
            run.font.name = fonte.name
            try:
                run.font.size = fonte.size
            except ValueError:   # w:sz fracionado ('19.92') gerado por conversor PDF->Word
                pass
        return run

    for tabela in tabelas:
        tb = doc.tables[int(tabela.ref)]
        c_at, c_ju = tabela.colunas.get("atend"), tabela.colunas["just"]
        if tabela.criar_just:
            grade = tb._tbl.tblGrid
            grade.append(copy.deepcopy(grade[-1]))
            for linha in tb.rows:
                ultima = linha._tr.tc_lst[-1]
                nova = copy.deepcopy(ultima)
                for par in nova.findall(".//{%s}p" % nova.nsmap["w"]):
                    par.getparent().remove(par)
                nova.append(copy.deepcopy(ultima.findall("{%s}p" % ultima.nsmap["w"])[0]))
                ultima.addnext(nova)
            for linha in tb.rows:
                linha.cells[c_ju].text = ""
            tb.rows[tabela.cabecalho].cells[c_ju].text = "JUSTIFICATIVA / CUSTOMIZAÇÃO"
        for num, ident, _, _ in tabela.linhas:
            if ident not in respostas:
                continue
            classe, just = respostas[ident][:2]
            cel = tb.rows[num].cells
            if c_at is not None:
                escrever(cel[c_at], tabela.rot[classe], cel[tabela.colunas["req"]].paragraphs[0])
            escrever(cel[c_ju], just, cel[tabela.colunas.get("req", c_ju)].paragraphs[0])
    doc.save(destino)


# ---------------------------------------------------------------- comandos
def selecionar(args):
    """Tabelas alvo: uma (--map ou a maior) ou, com --todas, as que tem lista de opcoes."""
    tabelas = ler(args.arquivo)
    if not tabelas:
        raise SystemExit("NENHUM BLOCO DE REQUISITOS DETECTADO - rode scan e informe --map")
    if getattr(args, "todas", False):
        # fica de fora aba de apoio (instrucao, legenda, resumo) e aba cuja lista e de controle interno
        # ('Aberto/Em analise/Resolvido'), nao escala de atendimento; aba de requisitos sem validacao entra
        controle = lambda t: t.rotulos and not t.escala_de_aderencia()
        escolhidas = [t for t in tabelas if not RE_ABA_APOIO.search(sem_acento(t.ref))
                      and not controle(t)] or tabelas
        for t in escolhidas:
            t.prefixar_ids()
    elif args.map and "!" in args.map:
        escolhidas = [t for t in tabelas if t.ref == args.map.split("!")[0]][:1] or tabelas[:1]
    else:
        escolhidas = [max(tabelas, key=lambda t: len(t.linhas))]
    manual = args.rotulos.split("|") if getattr(args, "rotulos", None) else None
    explicito = manual and all(re.match(r"^\s*[TPCRN]\s*=", m, re.I) for m in manual)
    for t in escolhidas:
        if explicito:
            t.rot = rotulos_explicitos(manual, t)
        else:
            t.rot = mapear_rotulos(manual or t.rotulos, None if manual else t.significados)
    return escolhidas


def descrever_rotulos(rot):
    return " | ".join("%s=%s" % (c, rot.get(c, "(sem opcao)")) for c in CLASSES)


def cmd_scan(args):
    for t in ler(args.arquivo):
        print("MAPA %s | requisitos=%d | preenchidos=%d | criar_justificativa=%s" % (
            t.mapa(), len(t.linhas), len(t.atuais), t.criar_just))
        if t.rotulos:
            print("ROTULOS %s" % descrever_rotulos(mapear_rotulos(t.rotulos, t.significados)))
        if t.campos:
            print("CAMPOS %s" % ", ".join("%s=%s%d" % (k, letra(c), l) for k, (l, c) in t.campos.items()))


def linha_pendente(tabela, ident, prio, req):
    marca = "[DESC] " if RE_DESCRITIVA.search(req) or "atend" not in tabela.colunas else ""
    curto = ident.split("!", 1)[1] if ident.startswith(tabela.ref + "!") else ident   # aba ja vem no MAPA
    saida = "%s|%s|%s%s" % (curto, prio_curta(prio), marca, req)
    if ident in tabela.atuais:
        atend, just = tabela.atuais[ident]
        saida += " || atual=%s :: %s" % (atend or "-", just[:LIMITE_ATUAL] or "-")
    return saida


def cmd_extract(args):
    cache = [] if args.all else ler_cache()
    auto, ultimo_rotulo = [], None
    for tabela in selecionar(args):
        pend = []
        for _, ident, req, prio in tabela.linhas:
            achado = buscar_cache(cache, req)[0] if cache else None
            if achado:
                auto.append("%s\t%s\t%s" % (ident, achado[0], achado[1]))
            else:
                pend.append(linha_pendente(tabela, ident, prio, req))
        print("MAPA %s | total=%d | pendentes=%d" % (tabela.mapa(), len(tabela.linhas), len(pend)))
        rotulo = descrever_rotulos(tabela.rot) if "atend" in tabela.colunas else "-"
        if rotulo != ultimo_rotulo:   # repetido entre abas so gasta token
            print("ROTULOS %s" % rotulo)
            ultimo_rotulo = rotulo
        if pend:
            print("\n".join(pend))
    if auto:
        with open(args.auto, "w", encoding="utf-8") as fp:
            fp.write("\n".join(auto) + "\n")
    print("CACHE reaproveitadas=%d -> %s" % (len(auto), args.auto if auto else "-"))


def ler_respostas(caminhos):
    respostas = {}
    for caminho in caminhos:
        with open(caminho, encoding="utf-8") as fp:
            for linha in fp:
                partes = linha.rstrip("\n").split("\t")
                if len(partes) >= 3 and partes[1].strip().upper() in CLASSES:
                    packs = partes[3].strip() if len(partes) > 3 else ""
                    respostas[partes[0].strip()] = (partes[1].strip().upper(), partes[2].strip(), packs)
    return respostas


def relatar(tabelas, respostas, destino):
    linhas = [(i, p) for t in tabelas for _, i, _, p in t.linhas]
    vigentes = {i: respostas.get(i) for i, _ in linhas}
    faltando = [i for i, _ in linhas if not respostas.get(i) and not any(
        i in t.atuais and t.atuais[i][0] for t in tabelas)]
    contagem = " ".join("%s=%d" % (c, sum(1 for v in vigentes.values() if v and v[0] == c)) for c in CLASSES)
    print("GERADO %s" % destino)
    for rot in {descrever_rotulos(t.rot) for t in tabelas if "atend" in t.colunas}:
        print("ROTULOS %s" % rot)
    print("%s | sem resposta=%d" % (contagem, len(faltando)))
    if faltando:
        print("FALTAM %s" % ", ".join(faltando[:60]))
    obrig = [i for i, p in linhas if prio_curta(p) == "O" and (vigentes[i] or ("T",))[0] != "T"]
    if obrig:
        print("RISCO obrigatorios nao-Total=%d: %s" % (len(obrig), ", ".join(obrig)))


def completar_ids(respostas, tabelas):
    """Aceita id sem 'Aba!' quando ele existe numa unica aba."""
    por_curto = {}
    for t in tabelas:
        for _, ident, _, _ in t.linhas:
            por_curto.setdefault(ident.split("!", 1)[-1], []).append(ident)
    validos = {i for lista in por_curto.values() for i in lista}
    saida = {}
    for ident, valor in respostas.items():
        alvo = por_curto.get(ident, [])
        saida[alvo[0] if ident not in validos and len(alvo) == 1 else ident] = valor
    return saida


def recusar_sem_rotulo(tabelas, respostas):
    """Classe sem opcao equivalente na escala nao e gravada: nem rotulo de outro significado nem valor fora da lista."""
    recusados = sorted(i for t in tabelas if "atend" in t.colunas for _, i, _, _ in t.linhas
                       if i in respostas and respostas[i][0] not in t.rot)
    if recusados:
        print("RECUSADOS escala sem opcao equivalente a classe; itens NAO gravados: %s" % ", ".join(
            "%s(%s)" % (i, respostas[i][0]) for i in recusados))
        print('  -> rode de novo com --rotulos "T=<opcao>|P=<opcao>|N=<opcao>" usando opcoes da lista da RFP')
    return {i: v for i, v in respostas.items() if i not in recusados}


def cmd_apply(args):
    tabelas = selecionar(args)
    respostas = recusar_sem_rotulo(tabelas, completar_ids(ler_respostas(args.respostas), tabelas))
    desconhecidas = set(respostas) - {i for t in tabelas for _, i, _, _ in t.linhas}
    if desconhecidas:
        print("AVISO ids sem requisito correspondente: %s" % ", ".join(sorted(desconhecidas)[:20]))
    data = args.data or (datetime.date.today().strftime("%d/%m/%Y") if args.fornecedor else None)
    cabecalho = {"fornecedor": args.fornecedor, "data": data}
    base, ext = os.path.splitext(args.arquivo)
    destino = args.out or (base + SUFIXO + ext)
    if ext.lower() in (".xlsx", ".xlsm"):
        aplicar_xlsx(args.arquivo, destino, tabelas, respostas, cabecalho)
    else:
        aplicar_docx(args.arquivo, destino, tabelas, respostas, cabecalho)
    relatar(tabelas, respostas, destino)


def cmd_cache(args):
    tabelas = selecionar(args)
    texto = {ident: req for t in tabelas for _, ident, req, _ in t.linhas}
    vistos = set()
    for caminho in (CACHE, CACHE_LOCAL):
        if os.path.exists(caminho):
            with open(caminho, encoding="utf-8") as fp:
                vistos |= {norm(l.split("\t")[1]) for l in fp if "\t" in l}
    novos = 0
    os.makedirs(PASTA_CACHE, exist_ok=True)
    with open(CACHE_LOCAL, "a", encoding="utf-8") as saida:
        for ident, (classe, just, _) in completar_ids(ler_respostas(args.respostas), tabelas).items():
            req = texto.get(ident)
            if not req or norm(req) in vistos:
                continue
            vistos.add(norm(req))
            saida.write("%s\t%s\t%s\n" % (classe, req, just))
            novos += 1
    print("CACHE +%d entradas -> %s" % (novos, os.path.normpath(CACHE_LOCAL)))


def main():
    p = argparse.ArgumentParser(prog="rfp")
    sub = p.add_subparsers(dest="cmd")
    for nome in ("scan", "extract", "apply", "cache"):
        s = sub.add_parser(nome)
        s.add_argument("arquivo")
        s.add_argument("--map", default=None)
        s.add_argument("--todas", action="store_true")
        if nome in ("apply", "cache"):
            s.add_argument("respostas", nargs="+")
        if nome == "extract":
            s.add_argument("--all", action="store_true")
            s.add_argument("--auto", default="auto.tsv")
        if nome in ("extract", "apply"):
            s.add_argument("--rotulos", default=None)
        if nome == "apply":
            s.add_argument("--out", default=None)
            s.add_argument("--fornecedor", default=None)
            s.add_argument("--data", default=None)
    args = p.parse_args()
    if not args.cmd:
        p.print_help()
        return
    {"scan": cmd_scan, "extract": cmd_extract, "apply": cmd_apply, "cache": cmd_cache}[args.cmd](args)


if __name__ == "__main__":
    main()
