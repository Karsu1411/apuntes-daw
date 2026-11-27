---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut00-fundamentos-html5
estado: activo
fecha: 2026-11-21
resumen: "a href con ruta absoluta (otra web), relativa (desde el archivo actual; ../ sube una carpeta), ancla (#id), mailto: o tel:; target=\"_blank\" con rel=\"noopener\" y texto que dice a dónde lleva"
fuente: "Aula virtual de DIW (Helena Corroto), UT0 - HTML: temario «UT0 · Fundamentos de HTML5» y diapositivas, apartado 0.4–0.5"
aliases: ["Enlaces y rutas (HTML)"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/html-css, flashcards/diw]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-visual]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# Enlaces y rutas

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/_MOC|UT00 — Fundamentos de HTML5]]

## Concepto

`a` (de *anchor*, ancla) crea un enlace con `href`. La ruta puede ser **absoluta** (`https://…`, para otras webs), **relativa** (desde el archivo en el que estás: `contacto.html`, `img/logo.png`, `../index.html`, donde `../` sube una carpeta), un **ancla** (`#id`, a un punto de la página), `mailto:` o `tel:`. `target="_blank"` abre en pestaña nueva y siempre va con `rel="noopener"`. El texto del enlace dice a dónde lleva. Nombres de archivo en minúsculas, sin espacios, tildes ni ñ: los servidores distinguen mayúsculas.

## Sintaxis

```html
<a href="https://www.w3.org">W3C</a>                      <!-- absoluta -->
<a href="paginas/carta.html">Carta</a>                     <!-- relativa -->
<a href="../index.html">Inicio</a>                         <!-- sube una carpeta -->
<a href="#contacto">Ir a contacto</a>                       <!-- ancla al id -->
<a href="mailto:info@ejemplo.com">Escríbenos</a>
<a href="tel:+34910000000">Llámanos</a>
<a href="https://www.openstreetmap.org" target="_blank" rel="noopener">Mapa (pestaña nueva)</a>
```

## Ejemplo mínimo

Estructura `index.html`, `img/logo.svg` y `paginas/carta.html`. Desde `paginas/carta.html`: `../img/logo.svg` y `../index.html`.

Cómo verificarlo: abre `carta.html` y pulsa cada enlace; si el logo no se ve, la ruta está mal (F12 → Red da 404).

## Errores encontrados

- **Rutas del disco** (`C:\...`) o barras invertidas: solo funcionan en tu ordenador.
- Copiar un `header` a `paginas/` sin añadir `../`.
- "Pincha aquí" como texto del enlace (accesibilidad).
- `Sobre Mí.html` con mayúsculas, espacio y tilde: "la imagen no se ve" en el servidor.

## Cuándo usarlo frente a alternativas

- Relativas para los archivos propios (la web se puede mover de carpeta); absolutas solo para otras webs.

## Preguntas de repaso
Estás en `paginas/servicios.html`: escribe la ruta a `img/logo.png` de la raíz;;`../img/logo.png`
¿Qué se añade siempre junto a `target="_blank"` y por qué?;;`rel="noopener"`, para que la página nueva no pueda controlar la tuya.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Imagenes-HTML|Imágenes]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Listas-HTML|Listas]]
