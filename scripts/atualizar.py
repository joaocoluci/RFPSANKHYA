# -*- coding: utf-8 -*-
"""Atualiza a skill a partir do GitHub (git pull --ff-only), no maximo uma vez a cada INTERVALO.

Nunca descarta trabalho local: com alteracoes nao commitadas (ex.: cache novo) ou historico
divergente, so avisa e segue com a versao instalada. Sem rede/git, segue em silencio.
Uso: python atualizar.py [--forcar]
"""
import os
import subprocess
import sys
import time

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARCA = os.path.join(RAIZ, ".ultima_atualizacao")
INTERVALO = 12 * 3600   # segundos entre consultas ao remoto
TEMPO_GIT = 20          # segundos; rede lenta nao pode travar o preenchimento


def git(*args):
    r = subprocess.run(["git", "-C", RAIZ] + list(args), capture_output=True, text=True, timeout=TEMPO_GIT)
    return r.returncode, (r.stdout + r.stderr).strip()


def recente():
    return os.path.exists(MARCA) and time.time() - os.path.getmtime(MARCA) < INTERVALO


def atualizar():
    if not os.path.isdir(os.path.join(RAIZ, ".git")):
        return "SEM GIT - instale com git clone para receber atualizacoes"
    if git("status", "--porcelain", "--untracked-files=no")[1]:
        return "PULADO - alteracoes locais nao enviadas (git add/commit/push antes)"
    antes = git("rev-parse", "HEAD")[1]
    codigo, saida = git("pull", "--ff-only", "-q")
    if codigo != 0:
        return "PULADO - %s" % saida.splitlines()[-1] if saida else "PULADO"
    open(MARCA, "w").close()
    return "ATUALIZADO - releia o SKILL.md" if git("rev-parse", "HEAD")[1] != antes else "SEM MUDANCA"


def main():
    if "--forcar" not in sys.argv and recente():
        return
    try:
        print("SKILL %s" % atualizar())
    except (OSError, subprocess.SubprocessError):
        pass   # sem git no PATH ou rede travada: segue com a versao instalada


if __name__ == "__main__":
    main()
