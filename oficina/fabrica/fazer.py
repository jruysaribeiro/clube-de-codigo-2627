# A FABRICA
# Faz, para cada jogo da Oficina, o ficheiro com as impressoes digitais dele:
# a do ficheiro tal como vai agora no repositorio, e as de cada coisa do jogo
# (cada funcao, cada constante, cada ficha) em todas as versoes que ele ja
# teve. E com isto que a Oficina:
#   - traz para a versao de agora um jogo guardado numa versao mais antiga,
#     ficando so com o que a crianca fez (ve "atualizar" no juntar.py);
#   - sabe que o ficheiro de um jogo ainda esta como veio, para o "Repor o
#     original" acompanhar as versoes novas.
#
# CORRE-SE SEMPRE QUE SE MUDA UM JOGO, ja com a mudanca no git (commit feito):
#
#     python3 oficina/fabrica/fazer.py
#
# e faz-se commit dos .json que mudarem. Se ficar esquecido nao se estraga
# nada: a Oficina repara que o jogo ja nao e o da fabrica e abre os jogos
# guardados tal como vieram, como fazia antes. (O --verificar avisa.)
#
# Precisa do git, porque vai la buscar as versoes antigas. So quem mantem o
# repositorio e que corre isto: os computadores da sala nao precisam.

import hashlib
import json
import os
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
OFICINA = os.path.dirname(AQUI)
RAIZ = os.path.dirname(OFICINA)
sys.path.insert(0, OFICINA)

import juntar  # noqa: E402
from jogos import JOGOS  # noqa: E402

VERSOES_NO_MAXIMO = 60


def git(*argumentos):
    feito = subprocess.run(["git", "-C", RAIZ] + list(argumentos), capture_output=True)
    if feito.returncode != 0:
        raise SystemExit("O git falhou: " + feito.stderr.decode("utf-8", "replace").strip())
    return feito.stdout.decode("utf-8")


def fazer(modulo):
    config = __import__("jogos." + modulo, fromlist=["FICHEIRO"])
    ficheiro = config.FICHEIRO
    if git("status", "--porcelain", "--", ficheiro).strip():
        raise SystemExit(ficheiro + " tem mudanças que ainda não estão no git. Faz commit primeiro (ou desfaz).")
    versoes = []
    atual = None
    for commit in git("log", "--format=%H", "-n", str(VERSOES_NO_MAXIMO), "--", ficheiro).split():
        fonte = git("show", commit + ":" + ficheiro).replace("\r\n", "\n")
        if atual is None:
            atual = hashlib.sha1(fonte.encode("utf-8")).hexdigest()
        try:
            marcas, chaves = juntar.marcas_de(fonte)
        except SyntaxError:
            continue             # uma versao que nem era Python: nao conta
        versoes.append({"marcas": sorted(set(marcas)), "chaves": chaves})
    destino = os.path.join(AQUI, os.path.splitext(os.path.basename(ficheiro))[0] + ".json")
    with open(destino, "w", encoding="utf-8", newline="\n") as f:
        json.dump({"atual": atual, "versoes": versoes}, f, ensure_ascii=False, separators=(",", ":"))
        f.write("\n")
    # Nos jogos em que os jogos guardados sao trazidos para a versao de agora,
    # vai tambem uma copia do jogo tal como esta no repositorio: e por cima
    # dela que se poe o que a crianca fez, esteja como estiver o ficheiro do
    # jogo no computador dela.
    copia = os.path.join(AQUI, os.path.basename(ficheiro) + ".fabrica")
    if getattr(config, "ATUALIZA_JOGOS_GUARDADOS", False):
        with open(copia, "w", encoding="utf-8", newline="\n") as f:
            f.write(git("show", "HEAD:" + ficheiro).replace("\r\n", "\n"))
    elif os.path.exists(copia):
        os.remove(copia)
    print(config.NOME + ": " + str(len(versoes)) + " versões -> " + os.path.relpath(destino, RAIZ))


if __name__ == "__main__":
    for modulo in JOGOS:
        fazer(modulo)
