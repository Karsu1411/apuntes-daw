"""Regenera el índice del README.md entre las marcas INDICE:INICIO e
INDICE:FIN, a partir de lo que hay publicado en 02-Areas/DAW/Año-2/.

Uso: python3 indice.py REPO
"""
import re
import sys
from pathlib import Path
from urllib.parse import quote

RAIZ = Path("02-Areas/DAW/Año-2")
INICIO, FIN = "<!-- INDICE:INICIO -->", "<!-- INDICE:FIN -->"


def titulo(carpeta):
    """El primer '# ' del _MOC.md de la carpeta, o su nombre."""
    moc = carpeta / "_MOC.md"
    if moc.exists():
        for linea in moc.read_text(encoding="utf-8").splitlines():
            if linea.startswith("# "):
                return linea[2:].strip()
    return carpeta.name.replace("-", " ")


def enlace(texto, ruta):
    return f"[{texto}]({quote(ruta.as_posix())})"


def main(repo):
    repo = Path(repo)
    lineas = []
    for modulo in sorted(p for p in (repo / RAIZ).iterdir() if p.is_dir()):
        lineas.append(f"\n### {modulo.name.replace('-', ' ')}\n")
        for seccion in sorted(p for p in modulo.iterdir() if p.is_dir()):
            rel = seccion.relative_to(repo)
            sueltas = sorted(f for f in seccion.glob("*.md") if f.name != "_MOC.md")
            grupos = sorted(p for p in seccion.iterdir() if p.is_dir() and p.name != "Adjuntos")
            cabecera = enlace(seccion.name, rel / "_MOC.md") if (seccion / "_MOC.md").exists() else seccion.name
            lineas.append(f"- **{cabecera}**")
            for g in grupos:
                n = len(list(g.rglob("*.md")))
                destino = g / "_MOC.md" if (g / "_MOC.md").exists() else g
                lineas.append(f"  - {enlace(titulo(g), destino.relative_to(repo))} ({n} notas)")
            for f in sueltas:
                lineas.append(f"  - {enlace(f.stem.replace('-', ' '), f.relative_to(repo))}")
    readme = repo / "README.md"
    texto = readme.read_text(encoding="utf-8")
    nuevo = re.sub(re.escape(INICIO) + r".*?" + re.escape(FIN),
                   lambda _: INICIO + "\n" + "\n".join(lineas) + "\n\n" + FIN,
                   texto, flags=re.DOTALL)
    readme.write_text(nuevo, encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1])
