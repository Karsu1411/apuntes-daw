---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut02-estilos-con-css
estado: activo
fecha: 2026-11-21
resumen: "px fijo para bordes y sombras, % del padre para anchos fluidos, rem (múltiplo de la letra de la página, 16 px) para letras y espacios, em del propio elemento, vw/vh de la ventana y fr en Grid"
fuente: "Aula virtual de DIW (Helena Corroto), UT2 Estilos con CSS, diapositivas de los apartados 2.1 a 2.6, apartado 2.1"
aliases: ["Unidades (CSS)"]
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

# Unidades de medida

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/_MOC|UT02 — Estilos con CSS]]

## Concepto

CSS tiene unidades **absolutas** (`px`) y **relativas**: al padre (`%`), a la letra de la página (`rem`, 1 rem = 16 px por defecto), a la letra del propio elemento (`em`), a la ventana (`vw`, `vh`: 1 % del ancho o alto) y al espacio libre de una rejilla (`fr`).

## Sintaxis

```css
.tarjeta { border: 1px solid #ccc; }     /* px: detalles */
.contenedor { width: 90%; }              /* %: anchos fluidos */
h1 { font-size: 2rem; margin-bottom: 1rem; }  /* rem: letra y espacios */
.boton { padding: 0.5em 1em; }           /* em: espacio relativo a su texto */
.portada { min-height: 100vh; }          /* vh: alto de la ventana */
.rejilla { grid-template-columns: 1fr 2fr; }  /* fr: fracciones en Grid */
```

## Ejemplo mínimo

```html
<html style="font-size: 20px"><h1 style="font-size: 2rem">Título</h1></html>
```
Cómo verificarlo: en F12 → Calculado, el `font-size` del `h1` es 40 px (2 × 20). Cambia el tamaño de letra del navegador y los `rem` crecen; los `px` no.

## Errores encontrados

- **Todo en px:** la web no respeta el tamaño de letra que el usuario elige en el navegador (accesibilidad). Letras y espacios en `rem`.
- `em` anidados: se multiplican (un `1.2em` dentro de otro `1.2em` es 1,44).

## Cuándo usarlo frente a alternativas

| Unidad | Para |
|---|---|
| `px` | Bordes, sombras, detalles |
| `%` | Anchos fluidos |
| `rem` | Tamaños de letra y espaciados |
| `em` | Espacios relativos al texto del elemento |
| `vw` / `vh` | Bloques que ocupan la pantalla |
| `fr` | Columnas de Grid |

## Preguntas de repaso
¿Qué diferencia hay entre `rem` y `em`?;;`rem` es múltiplo de la letra de la página (`html`, 16 px por defecto); `em`, de la letra del propio elemento (y se acumula al anidar).
¿Qué unidad para letras y espacios, y por qué no `px`?;;`rem`: respeta el tamaño de letra que el usuario elige en el navegador.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Clamp|Textos fluidos con clamp()]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Media-Queries|Media queries]]
- Fuente: diapositivas de la UT2, apartados 2.1 a 2.6, 15
