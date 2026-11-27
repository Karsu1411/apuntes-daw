"""Copia los apuntes publicables de 02-Areas/DAW/Año-2/ y los sanea.

Uso: python3 copiar_y_sanear.py ORIGEN DESTINO

ORIGEN es la carpeta 02-Areas/DAW/Año-2 del vault (checkout disperso) y
DESTINO una carpeta vacía donde se deja la misma estructura bajo
02-Areas/DAW/Año-2/ (así los [[enlaces]] con ruta completa siguen
funcionando al abrir el repo como vault de Obsidian).

Qué se copia: de cada módulo, solo sus carpetas Unidades/, Temas/ y
Gramatica/. Qué se salta:
- cualquier carpeta Adjuntos/;
- cualquier archivo o carpeta con "examen" o "entrega" en el nombre;
- las notas sin contenido todavía (etiqueta flujo/incompleto) y las de
  preparación de exámenes (etiqueta formato/examen).

Qué se sanea en los .md:
- secciones cuyo título habla de exámenes, recuperaciones o calificaciones
  (con todos sus subapartados), callouts con ese título y líneas sueltas
  sobre exámenes propios ("no me presenté", "sin entregar"...);
- enlaces file:/// y notion.so pasan a solo texto;
- correos @educa.madrid.org se quitan;
- [[enlaces]] a notas que no se publican pasan a solo texto, y las
  imágenes incrustadas que no se publican, a un aviso.

Solo escribe recuentos en la salida: nunca contenido de las notas.
"""
import re
import shutil
import sys
from collections import Counter
from pathlib import Path, PurePosixPath

CARPETAS = ("Unidades", "Temas", "Gramatica")
RUTA_PUBLICA = PurePosixPath("02-Areas/DAW/Año-2")
PROHIBIDO = re.compile(r"examen|entrega", re.IGNORECASE)
FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.DOTALL)
NO_PUBLICAR = re.compile(r"flujo/incompleto|formato/examen")
IMAGEN = re.compile(r"\.(png|jpe?g|webp|gif|svg|bmp)$", re.IGNORECASE)

PRIVADO = r"(?:file:///|https?://(?:www\.)?notion\.so/)"
# [texto](file:///...) o [texto](https://notion.so/...) -> texto
ENLACE_MD = re.compile(r"\[([^\]]*)\]\(" + PRIVADO + r"[^)]*\)")
# <file:///...> o <https://notion.so/...> -> nada
ENLACE_ANGULAR = re.compile(r"<" + PRIVADO + r"[^>]*>")
# URL suelta
ENLACE_SUELTO = re.compile(PRIVADO + r"[^\s)\]>`\"']*")
CORREO = re.compile(r"[\w.+-]+@educa\.madrid\.org", re.IGNORECASE)

# títulos de sección o de callout que se quitan enteros
TITULO_PERSONAL = re.compile(
    r"errores de examen|recuperaci[oó]n|calificaci|mis notas|suspens|no me present",
    re.IGNORECASE)
# líneas sueltas sobre exámenes propios
LINEA_PERSONAL = re.compile(
    r"no me present|no presentad|\b(?:a|de|en|para)? ?la recuperaci[oó]n\b|suspend[ií]|"
    r"\bcalific[oó]\b|sin entregar|no entregad|entregar tarde|mi nota\b|"
    # una nota numérica junto a examen, prueba o cuestionario ("Examen UD2: 7,15")
    r"(?:examen|prueba|cuestionario)\b[^.\n]*?\*{0,2}\b\d{1,2},\d{1,2}\b(?! ?(?:€|%))|"
    r"\bnota \*{0,2}\d{1,2},\d|\b\d{1,2}(?:,\d{1,2})? sobre 1?0\b|\bde \d{1,2} puntos\b",
    re.IGNORECASE)
TITULO = re.compile(r"(#{1,6}) +(.*)")
# subtítulo en negrita de un grupo de enlaces ("**Examen**"): se quita con su lista
GRUPO_PERSONAL = re.compile(r"\*\*[^*]*(?:examen|recuperaci)[^*]*\*\*\s*", re.IGNORECASE)
# frase del resumen del frontmatter sobre exámenes propios
RESUMEN_PERSONAL = re.compile(r"[;,][^;,\"]*(?:recuperaci[oó]n|no presentad|calificaci)[^;,\"]*", re.IGNORECASE)
CALLOUT = re.compile(r"> *\[!\w+\][-+]? *(.*)")
WIKI = re.compile(r"(!?)\[\[([^\]]+)\]\]")


def recortar(linea):
    """Quita de una línea la cláusula o frase personal. Devuelve la línea
    recortada, o None si no queda nada aprovechable."""
    P = LINEA_PERSONAL.pattern
    pasos = (
        r"[;,] *[^;,()]*(?:" + P + r")[^;,()]*(?=\))",       # dentro de un paréntesis
        r"; *[^;]*?(?:" + P + r")[^;]*?(?=[.;]|$)",            # cláusula tras ;
        r"(?:(?<=[.!?]) +|^)[^.!?]*?(?:" + P + r")[^.!?]*?(?:[.!?](?=\s|$)|$)",  # frase
    )
    for patron in pasos:
        if not LINEA_PERSONAL.search(linea):
            break
        linea = re.sub(patron, "", linea, flags=re.IGNORECASE)
    if LINEA_PERSONAL.search(linea) or not re.sub(r"^[\s>*-]*(\d+\.)?", "", linea).strip():
        return None
    return linea.rstrip()


def etiquetas(texto):
    m = FRONTMATTER.match(texto)
    return m.group(1) if m else ""


def quitar_personal(texto, cuenta):
    """Quita secciones, callouts y líneas sobre exámenes propios, sin
    tocar el frontmatter ni los bloques de código."""
    m = FRONTMATTER.match(texto)
    cabecera, cuerpo = (m.group(0), texto[m.end():]) if m else ("", texto)
    limpia = "\n".join(RESUMEN_PERSONAL.sub("", l) if l.startswith("resumen:") else l
                        for l in cabecera.split("\n"))
    if limpia != cabecera:
        cuenta["resúmenes recortados"] += 1
        cabecera = limpia
    salida = []
    en_grupo = False        # quitando la lista de un grupo "**Examen**"
    cortado = None          # nivel del título de la sección que se está quitando
    en_callout = False      # quitando un callout
    en_linea = False        # quitando la continuación de una línea personal
    en_codigo = False
    for linea in cuerpo.split("\n"):
        if linea.lstrip().startswith("```"):
            en_codigo = not en_codigo
            en_callout = en_linea = False
            if cortado is None:
                salida.append(linea)
            continue
        if not en_codigo:
            t = TITULO.match(linea)
            if t:
                nivel = len(t.group(1))
                en_callout = en_linea = False
                if cortado is not None and nivel <= cortado:
                    cortado = None
                if cortado is None and TITULO_PERSONAL.search(t.group(2)):
                    cortado = nivel
                    cuenta["secciones quitadas"] += 1
                    continue
        if cortado is not None:
            continue
        if not en_codigo:
            if en_callout:
                if linea.startswith(">"):
                    continue
                en_callout = False
            c = CALLOUT.match(linea)
            if c and TITULO_PERSONAL.search(c.group(1)):
                en_callout = True
                cuenta["callouts quitados"] += 1
                continue
            if en_grupo:
                if linea.lstrip().startswith(("- ", "* ")) or (linea.startswith((" ", "\t")) and linea.strip()):
                    continue
                en_grupo = False
            if GRUPO_PERSONAL.fullmatch(linea.strip() + " "):
                en_grupo = True
                cuenta["grupos de enlaces quitados"] += 1
                continue
            if en_linea:
                # continuación sangrada de un elemento de lista quitado
                if linea.startswith((" ", "\t")) and linea.strip():
                    continue
                en_linea = False
            if LINEA_PERSONAL.search(linea):
                recortada = recortar(linea)
                if recortada is None:
                    en_linea = True
                    cuenta["líneas quitadas"] += 1
                    continue
                cuenta["frases quitadas"] += 1
                linea = recortada
        salida.append(linea)
    return cabecera + "\n".join(salida)


def clase_de(destino):
    """Para el recuento: a qué tipo de nota no publicada apunta un enlace."""
    if "/Adjuntos/" in destino or IMAGEN.search(destino):
        return "Adjuntos e imágenes"
    if not destino.startswith("02-Areas/DAW/"):
        return "fuera de DAW (03-Recursos, 99-Sistema...)" if "/" in destino else "por nombre, sin ruta"
    partes = PurePosixPath(destino).parts
    if len(partes) == 5 and partes[4] == "_MOC":
        return "_MOC de módulo"
    if len(partes) > 5 and partes[4] in CARPETAS:
        return "notas excluidas de Unidades/Temas/Gramatica (esqueletos, exámenes)"
    return "otras notas de DAW (raíz de módulo, Año-1, _MOC de DAW...)"


def enlaces_internos(texto, publicadas, nombres, cuenta):
    def cambiar(m):
        incrustado, dentro = m.group(1), m.group(2).replace("\\|", "|")
        destino, _, alias = dentro.partition("|")
        destino, _, apartado = destino.partition("#")
        destino = destino.strip().removesuffix(".md")
        if not destino:
            return m.group(0)       # enlace a un apartado de la misma nota
        if not IMAGEN.search(destino):
            publicada = destino in publicadas if "/" in destino else destino in nombres
            if publicada:
                return m.group(0)
        cuenta["enlaces a no publicadas → " + clase_de(destino)] += 1
        if incrustado and IMAGEN.search(destino):
            return "*[imagen no publicada]*"
        return alias.strip() or apartado.strip() or PurePosixPath(destino).name
    return WIKI.sub(cambiar, texto)


def sanear(texto, publicadas, nombres, cuenta):
    texto = quitar_personal(texto, cuenta)
    texto = ENLACE_MD.sub(r"\1", texto)
    texto = ENLACE_ANGULAR.sub("", texto)
    texto = ENLACE_SUELTO.sub("", texto)
    texto = CORREO.sub("[correo omitido]", texto)
    return enlaces_internos(texto, publicadas, nombres, cuenta)


def publicable(relativa):
    return not any(p == "Adjuntos" or PROHIBIDO.search(p) for p in relativa.parts)


def main(origen, destino):
    origen, destino = Path(origen), Path(destino) / RUTA_PUBLICA
    cuenta = Counter()
    elegidos = []
    for modulo in sorted(p for p in origen.iterdir() if p.is_dir()):
        for carpeta in CARPETAS:
            base = modulo / carpeta
            if not base.is_dir():
                continue
            for archivo in sorted(base.rglob("*")):
                relativa = archivo.relative_to(origen)
                if not archivo.is_file() or not publicable(relativa):
                    continue
                if archivo.suffix == ".md":
                    if NO_PUBLICAR.search(etiquetas(archivo.read_text(encoding="utf-8"))):
                        cuenta["notas excluidas por etiqueta"] += 1
                        continue
                elegidos.append(relativa)
    publicadas = {(RUTA_PUBLICA / r.with_suffix("")).as_posix() for r in elegidos if r.suffix == ".md"}
    nombres = {PurePosixPath(p).name for p in publicadas}
    for relativa in elegidos:
        archivo, salida = origen / relativa, destino / relativa
        salida.parent.mkdir(parents=True, exist_ok=True)
        if archivo.suffix == ".md":
            texto = archivo.read_text(encoding="utf-8")
            limpio = sanear(texto, publicadas, nombres, cuenta)
            cuenta["notas saneadas"] += limpio != texto
            salida.write_text(limpio, encoding="utf-8")
        else:
            shutil.copy2(archivo, salida)
    print(f"{len(elegidos)} archivos copiados")
    for clave, n in sorted(cuenta.items()):
        print(f"  {clave}: {n}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
