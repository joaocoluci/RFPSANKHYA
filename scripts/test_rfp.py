# -*- coding: utf-8 -*-
"""Teste minimo da deteccao do rfp.py com layouts reais reproduzidos em arquivos sinteticos.

python test_rfp.py   -> imprime OK ou para no primeiro assert
Casos: (1) cabecalho mesclado + lista por nome definido + comentario do cliente x do fornecedor;
(2) escala de codigos N/C/P/D/X no cabecalho com legenda em outra aba; (3) docx com '#', codigos e
questionario Pergunta/Resposta; (4) varias abas SID/Criterio Macro/Requisitos com lista em outra aba,
mais apply T/P/C/R/N e id sem prefixo de aba; (5) cache local com prioridade sobre o compartilhado; (6) escala sem opcao
equivalente (Pass/Fail): apply recusa P/C, --rotulos explicito grava e opcao fora da lista e erro;
(7) escala de tres opcoes mapeada por significado, nunca por posicao; (8) cabecalho abaixo de linha com
as mesmas celulas distintas; (9) --todas inclui aba com atendimento sem lista de validacao e exclui aba de instrucao e de
lista de controle interno (Aberto/Em analise/Resolvido); (10) --todas mantem aba Sim/Nao junto de
aba com escala, com P/C/R sem equivalente.
"""
import argparse
import os
import subprocess
import sys
import tempfile

import docx
import openpyxl
from openpyxl.workbook.defined_name import DefinedName
from openpyxl.worksheet.datavalidation import DataValidation

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import rfp  # noqa: E402

PASTA = tempfile.mkdtemp(prefix="rfp_teste_")


def caminho(nome):
    return os.path.join(PASTA, nome)


def selecionar(arquivo, todas=True):
    return rfp.selecionar(argparse.Namespace(arquivo=arquivo, todas=todas, map=None, rotulos=None))


def caso_mesclado_nome_definido():
    wb = openpyxl.Workbook()
    leg = wb.active
    leg.title = "Legenda"
    leg["B11"], leg["C11"] = "Grau de Aderência", "Entendimento"
    for i, (rot, txt) in enumerate([("Atende", "O produto atende plenamente a necessidade."),
                                    ("Customizável", "O produto atende com customizações."),
                                    ("Não Atende", "O produto não atende a necessidade.")]):
        leg.cell(12 + i, 2, rot), leg.cell(12 + i, 3, txt)
    wb.defined_names["ADERENCIA"] = DefinedName("ADERENCIA", attr_text="Legenda!$B$12:$B$14")
    ws = wb.create_sheet("Livros Fiscais")
    for col, txt in zip("BDEFGH", ["Requerimentos", "Importância", "Aderência", "Módulo que atende",
                                   "Comentários CLIENTE", "Comentários Fornecedor"]):
        ws[col + "6"] = txt
    ws.merge_cells("B6:C6")
    for i, (ident, req) in enumerate([("1.0", "Postura proativa de alertas fiscais"), ("2.1", "IRPJ"), ("2.2", "CSLL")]):
        ws.cell(8 + i, 2, ident), ws.cell(8 + i, 3, req), ws.cell(8 + i, 4, "Essencial")
    dv = DataValidation(type="list", formula1="ADERENCIA")
    dv.add("E8:E10")
    ws.add_data_validation(dv)
    wb.save(caminho("fiscal.xlsx"))
    tabelas = selecionar(caminho("fiscal.xlsx"))
    assert [t.ref for t in tabelas] == ["Livros Fiscais"], [t.ref for t in tabelas]
    t = tabelas[0]
    assert t.colunas == {"id": 1, "req": 2, "prio": 3, "atend": 4, "just": 7}, t.colunas
    assert [l[1] for l in t.linhas] == ["Livros Fiscais!1.0", "Livros Fiscais!2.1", "Livros Fiscais!2.2"]
    assert (t.rot["T"], t.rot["C"], t.rot["N"]) == ("Atende", "Customizável", "Não Atende"), t.rot
    assert "P" not in t.rot and "R" not in t.rot, t.rot   # Parcial nao vira "Customizavel"


def caso_escala_codigos_xlsx():
    wb = openpyxl.Workbook()
    ins = wb.active
    ins.title = "0. Instruções"
    ins["A4"], ins["B4"] = "Escala", "N=Nativo | C=Configurável | P=Parceiro | D=Em desenvolvimento | X=Não disponível"
    ws = wb.create_sheet("1. Financas")
    ws["A1"] = "3.2 Finanças e Contabilidade"
    for col, txt in zip("ABCDEF", ["#", "Requisito", "Descrição (RFP)", "Class.\n(RFP)", "Status\n(N/C/P/ P+/D/X)",
                                   "Observações do Fornecedor"]):
        ws[col + "2"] = txt
    ws.append(["F01", "Contabilidade geral", "Razão e balancete", "M", None, None])
    ws.append(["F02", "Contas a pagar", None, "D", "N", "Nativo"])
    wb.save(caminho("codigos.xlsx"))
    t = selecionar(caminho("codigos.xlsx"))[0]
    assert t.colunas == {"id": 0, "req": 1, "desc": 2, "prio": 3, "atend": 4, "just": 5}, t.colunas
    assert t.linhas[0][2] == "Contabilidade geral — Razão e balancete", t.linhas[0]
    assert (t.rot["T"], t.rot["R"], t.rot["N"]) == ("N", "P", "X"), t.rot
    assert "P" not in t.rot and "C" not in t.rot, t.rot   # D = "Em desenvolvimento" e roadmap, nao classe
    assert t.atuais == {"1. Financas!F02": ("N", "Nativo")}, t.atuais


def caso_docx():
    d = docx.Document()
    for linhas in ([["Código", "Significado"], ["N", "Nativo — sem configuração adicional"],
                    ["C", "Configurável — parametrização"], ["P", "Parceiro — produto de terceiro"],
                    ["D", "Em desenvolvimento — roadmap"], ["X", "Não disponível — fora do escopo"]],
                   [["Módulo", "Descrição resumida", "Criticidade"], ["Finanças", "Contas a pagar", "Crítica"]],
                   [["#", "Capacidade", "Status (N/C/P/D/X)", "Observações do Fornecedor"],
                    ["F01", "Contabilidade geral", "", ""], ["F02", "Consolidação", "", ""]],
                   [["Pergunta", "Resposta do Fornecedor"], ["Modelo de licenciamento?", ""]]):
        tb = d.add_table(rows=len(linhas), cols=len(linhas[0]))
        for i, linha in enumerate(linhas):
            for j, txt in enumerate(linha):
                tb.rows[i].cells[j].text = txt
    d.save(caminho("rfi.docx"))
    tabelas = selecionar(caminho("rfi.docx"))
    assert [t.ref for t in tabelas] == ["2", "3"], [t.ref for t in tabelas]
    cap, perg = tabelas
    assert cap.colunas == {"id": 0, "req": 1, "atend": 2, "just": 3}, cap.colunas
    assert (cap.rot["T"], cap.rot["R"], cap.rot["N"]) == ("N", "P", "X"), cap.rot
    assert perg.colunas == {"req": 0, "just": 1} and perg.linhas[0][2] == "Modelo de licenciamento?"


def caso_varias_abas_e_apply():
    wb = openpyxl.Workbook()
    ins = wb.active
    ins.title = "Instrução Preenchimento"
    for i, rot in enumerate(["4 - Atende", "3 - Parcial", "2 - Customizado", "1 - Com Terceiro", "0 - Não Atende"]):
        ins.cell(9 + i, 2, rot)
    for aba in ("Cadastros", "Produto", "Vendas"):
        ws = wb.create_sheet(aba)
        ws["C1"] = aba
        for col, txt in zip("BCDEFG", ["SID", "Critério Macro", "Requisitos", "Nivel de Aderencia",
                                       "Nativo ou desenvolvimento?", "Como o requisito é atendido na solução"]):
            ws[col + "4"] = txt
        for i in range(1, 4):
            ws.cell(4 + i, 2, "%s_%d" % (aba[:3].upper(), i)), ws.cell(4 + i, 3, "Grupo")
            ws.cell(4 + i, 4, "Requisito %d de %s" % (i, aba))
        ws.cell(8, 3, "linha sem SID nao e requisito")
        dv = DataValidation(type="list", formula1="'Instrução Preenchimento'!$B$9:$B$13")
        dv.add("E5:E7")
        ws.add_data_validation(dv)
    wb.save(caminho("codigos.xlsx"))
    tabelas = selecionar(caminho("codigos.xlsx"))
    assert [t.ref for t in tabelas] == ["Cadastros", "Produto", "Vendas"], [t.ref for t in tabelas]
    assert all(t.colunas == {"atend": 4, "req": 3, "just": 6, "id": 1} for t in tabelas), tabelas[0].colunas
    assert sum(len(t.linhas) for t in tabelas) == 9

    resp = caminho("resp.tsv")
    with open(resp, "w", encoding="utf-8") as fp:   # 'PRO_1' sem 'Aba!' e unico: deve ser aceito
        fp.write("Cadastros!CAD_1\tT\tnativo\nCadastros!CAD_2\tP\tparcial\nCadastros!CAD_3\tC\tcustom\n"
                 "PRO_1\tR\tparceiro\nProduto!PRO_2\tN\tnao\n")
    saida = caminho("codigos_resp.xlsx")
    subprocess.run([sys.executable, os.path.join(AQUI, "rfp.py"), "apply", caminho("codigos.xlsx"), resp,
                    "--todas", "--out", saida], check=True, capture_output=True)
    wb = openpyxl.load_workbook(saida)
    gravado = [(wb[a].cell(l, 5).value, wb[a].cell(l, 7).value) for a, l in
               [("Cadastros", 5), ("Cadastros", 6), ("Cadastros", 7), ("Produto", 5), ("Produto", 6)]]
    assert gravado == [("4 - Atende", "nativo"), ("3 - Parcial", "parcial"), ("2 - Customizado", "custom"),
                       ("1 - Com Terceiro", "parceiro"), ("0 - Não Atende", "nao")], gravado


def caso_cache_local_prioritario():
    req = "Controle de lote e validade dos produtos"
    item = (rfp.tokens(req),)
    fontes = [[item + ("P", "local")], [item + ("T", "compartilhado")]]
    assert rfp.buscar_cache(fontes, req)[0] == ("P", "local")
    assert rfp.buscar_cache([[], fontes[1]], req)[0] == ("T", "compartilhado")
    assert rfp.buscar_cache([[], []], req)[0] is None


def rodar_apply(arquivo, resp, saida, *extra):
    r = subprocess.run([sys.executable, os.path.join(AQUI, "rfp.py"), "apply", arquivo, resp, "--out", saida]
                       + list(extra), capture_output=True, text=True, encoding="utf-8")
    return r.returncode, r.stdout + r.stderr


def caso_escala_sem_equivalente():
    """Pass/Fail: P, C e R nao tem opcao; apply recusa (lista os ids) em vez de gravar fora da lista."""
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Requisitos"
    for col, txt in zip("ABCD", ["ID", "Requisito", "Pass/Fail", "Comentário do fornecedor"]):
        ws[col + "1"] = txt
    for i in range(1, 4):
        ws.append(["R%d" % i, "Requisito %d" % i, None, None])
    dv = DataValidation(type="list", formula1='"Pass,Fail"')
    dv.add("C2:C4")
    ws.add_data_validation(dv)
    wb.save(caminho("passfail.xlsx"))
    resp = caminho("resp_pf.tsv")
    with open(resp, "w", encoding="utf-8") as fp:
        fp.write("R1\tT\tnativo\nR2\tP\tparcial\nR3\tC\tcustom\n")
    saida = caminho("passfail_resp.xlsx")
    codigo, texto = rodar_apply(caminho("passfail.xlsx"), resp, saida)
    assert codigo == 0 and "RECUSADOS" in texto and "R2(P)" in texto and "R3(C)" in texto, texto
    assert "--rotulos" in texto, texto
    ws = openpyxl.load_workbook(saida)["Requisitos"]
    assert [ws.cell(l, 3).value for l in (2, 3, 4)] == ["Pass", None, None]
    assert ws.cell(3, 4).value is None   # item recusado nao recebe nem a justificativa

    codigo, texto = rodar_apply(caminho("passfail.xlsx"), resp, saida, "--rotulos", "T=Pass|P=Fail|C=Fail|N=Fail")
    assert codigo == 0 and "RECUSADOS" not in texto, texto
    ws = openpyxl.load_workbook(saida)["Requisitos"]
    assert [ws.cell(l, 3).value for l in (2, 3, 4)] == ["Pass", "Fail", "Fail"]

    codigo, texto = rodar_apply(caminho("passfail.xlsx"), resp, saida, "--rotulos", "T=Pass|P=Parcial|N=Fail")
    assert codigo != 0 and "fora da lista" in texto and "Parcial" in texto, texto


def caso_tres_opcoes_por_significado():
    """Tres opcoes sem Parcial: P nao vira a 2a opcao; opcao sem significado nao recebe classe."""
    assert rfp.mapear_rotulos(["Sim", "Não", "Em análise"]) == {"T": "Sim", "N": "Não"}
    rot = rfp.mapear_rotulos(["Atende", "Customizado", "Não atende"])
    assert rot == {"T": "Atende", "C": "Customizado", "N": "Não atende"}, rot   # P recusado, nao vira C
    rot = rfp.mapear_rotulos(["Total", "Parcial", "Não atende"])
    assert rot == {"T": "Total", "P": "Parcial", "C": "Parcial", "R": "Parcial", "N": "Não atende"}, rot
    assert rfp.mapear_rotulos(["Alto", "Médio", "Baixo"]) == {}


def caso_cabecalho_apos_linha_cheia():
    """Linha de identificacao com 4 celulas acima do cabecalho de 4 colunas."""
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Req"
    ws.append(["Cliente", "Projeto ERP", "Versão 2", "Data 01/12"])
    ws.append(["ID", "Requisito", "Atendimento", "Justificativa"])
    ws.append(["1", "Emitir NF-e", None, None])
    ws.append(["2", "Controlar lote", None, None])
    wb.save(caminho("linha_cheia.xlsx"))
    t = selecionar(caminho("linha_cheia.xlsx"), todas=False)[0]
    assert t.cabecalho == 2 and t.colunas == {"id": 0, "req": 1, "atend": 2, "just": 3}, (t.cabecalho, t.colunas)
    assert [l[1] for l in t.linhas] == ["1", "2"], t.linhas


def caso_todas_aba_sem_validacao():
    wb = openpyxl.Workbook()
    for n, aba in enumerate(("Financeiro", "Fiscal", "Instruções", "Pendências")):
        ws = wb.active if n == 0 else wb.create_sheet()
        ws.title = aba
        ws.append(["ID", "Requisito", "Atendimento", "Justificativa"])
        ws.append(["%s1" % aba[:2], "Requisito de %s" % aba, None, None])
    dv = DataValidation(type="list", formula1='"Atende,Parcial,Não atende"')
    dv.add("C2:C2")
    wb["Financeiro"].add_data_validation(dv)
    controle = DataValidation(type="list", formula1='"Aberto,Em análise,Resolvido"')
    controle.add("C2:C2")
    wb["Pendências"].add_data_validation(controle)
    wb.save(caminho("sem_validacao.xlsx"))
    tabelas = selecionar(caminho("sem_validacao.xlsx"))
    assert [t.ref for t in tabelas] == ["Financeiro", "Fiscal"], [t.ref for t in tabelas]   # instrucao e lista de controle fora
    assert tabelas[1].rot["P"] == "Parcial", tabelas[1].rot   # sem lista: rotulos padrao


def caso_todas_aba_sim_nao():
    wb = openpyxl.Workbook()
    for n, (aba, opcoes) in enumerate((("Financeiro", '"Atende,Parcial,Não atende"'),
                                       ("Compras", '"Sim,Não"'), ("Estoque", '"Sim,Nao"'))):
        ws = wb.active if n == 0 else wb.create_sheet()
        ws.title = aba
        ws.append(["ID", "Requisito", "Atendimento", "Justificativa"])
        ws.append(["%s1" % aba[:2], "Requisito de %s" % aba, None, None])
        dv = DataValidation(type="list", formula1=opcoes)
        dv.add("C2:C2")
        ws.add_data_validation(dv)
    wb.save(caminho("sim_nao.xlsx"))
    tabelas = selecionar(caminho("sim_nao.xlsx"))
    assert [t.ref for t in tabelas] == ["Financeiro", "Compras", "Estoque"], [t.ref for t in tabelas]
    for t, nao in zip(tabelas[1:], ("Não", "Nao")):
        assert t.rot == {"T": "Sim", "N": nao}, t.rot   # P/C/R sem equivalente: apply recusa


if __name__ == "__main__":
    caso_mesclado_nome_definido()
    caso_escala_codigos_xlsx()
    caso_docx()
    caso_varias_abas_e_apply()
    caso_cache_local_prioritario()
    caso_escala_sem_equivalente()
    caso_tres_opcoes_por_significado()
    caso_cabecalho_apos_linha_cheia()
    caso_todas_aba_sem_validacao()
    caso_todas_aba_sim_nao()
    print("OK")
