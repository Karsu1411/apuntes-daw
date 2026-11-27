"""Hace un commit por módulo con los cambios ya copiados al repo, con un
mensaje que dice qué unidades (o temas) cambian, y uno final con el índice
del README y .ultimo-sha.

Uso: python3 commits.py REPO
Los mensajes salen solo de los archivos cambiados.
Autor y committer: los de git config del repo (los fija el workflow).
"""
import subprocess
import sys
from collections import defaultdict
from pathlib import PurePosixPath

RAIZ = "02-Areas/DAW/Año-2"
VERBO = {"A": "añadidas", "M": "modificadas", "D": "borradas"}


def git(repo, *args):
    return subprocess.run(["git", "-C", repo, *args], check=True,
                          capture_output=True, text=True).stdout


def main(repo):
    # cambios sin preparar: "??" nuevo, " M" modificado, " D" borrado
    salida = git(repo, "status", "--porcelain=v1", "-z", "-uall", "--", RAIZ)
    # módulo -> unidad -> estado -> cuántas
    cambios = defaultdict(lambda: defaultdict(lambda: defaultdict(int)))
    for entrada in filter(None, salida.split("\0")):
        estado, ruta = entrada[:2], entrada[3:]
        estado = "A" if estado == "??" else estado.strip()[0]
        partes = PurePosixPath(ruta).relative_to(RAIZ).parts
        modulo = partes[0]
        # Unidades/UT01-x/nota.md -> UT01-x; Gramatica/Topic.md -> Gramatica
        unidad = partes[2] if len(partes) > 3 else partes[1]
        cambios[modulo][unidad][estado] += 1
    for modulo, unidades in sorted(cambios.items()):
        resumen = ", ".join(sorted(unidades))
        cuerpo = []
        for unidad, estados in sorted(unidades.items()):
            detalle = ", ".join(f"{n} {VERBO.get(e, e)}" for e, n in sorted(estados.items()))
            cuerpo.append(f"- {unidad}: {detalle}")
        git(repo, "add", "-A", "--", f"{RAIZ}/{modulo}")
        git(repo, "commit", "-q", "-m", f"{modulo}: {resumen}", "-m", "\n".join(cuerpo))
        print(f"commit {modulo}: {resumen}")
    git(repo, "add", "-A", "--", "README.md", ".ultimo-sha")
    if git(repo, "diff", "--cached", "--name-only"):
        asunto = ("Actualizar índice del README y registro de sincronización" if cambios
                  else "Registrar sincronización sin cambios publicables")
        git(repo, "commit", "-q", "-m", asunto)
        print(f"commit: {asunto}")


if __name__ == "__main__":
    main(sys.argv[1])
