---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut01-planificacion-diseno-interfaz-web
estado: activo
fecha: 2026-11-21
resumen: "display: flex en el contenedor coloca sus hijos directos en una dimensión: flex-direction, justify-content (eje principal), align-items (eje transversal), gap y flex-wrap; para los componentes"
fuente: "Aula virtual de DIW (Helena Corroto), Tema 1: temario «UT1 · Planificación y diseño de la interfaz web» y diapositivas, apartado 1.8; los porqués, de la guía de estudio «UT1 · el porqué del diseño» (chat con Claude, 2026-10-30)"
aliases: ["Flexbox (CSS)"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/diseno-web, flashcards/diw]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-visual]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# Flexbox

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/_MOC|UT01 — Planificación y diseño de la interfaz web]]

## Concepto

**Flexbox** coloca los **hijos directos** de un contenedor en **una dimensión** (fila o columna). Se declara en el contenedor: `flex-direction` elige el eje principal, `justify-content` reparte en ese eje, `align-items` alinea en el transversal (por defecto `stretch`), `gap` separa y `flex-wrap` deja saltar de línea. Piensa **desde el contenido** (los ítems se reparten el espacio) y se anida: en la barra, el `header` coloca logo y `nav`, y el `ul` coloca los enlaces.

*[imagen no publicada]*
*[imagen no publicada]*
*[imagen no publicada]*

## Sintaxis

| Propiedad | Valores | Por defecto |
|---|---|---|
| `flex-direction` | `row`, `column` | `row` |
| `justify-content` | `flex-start`, `center`, `flex-end`, `space-between`, `space-around`, `space-evenly` | `flex-start` |
| `align-items` | `stretch`, `flex-start`, `center`, `flex-end` | `stretch` |
| `flex-wrap` | `nowrap`, `wrap` | `nowrap` |

```css
.centrado { display: flex; justify-content: center; align-items: center; }   /* centrar en los dos ejes */
```

## Ejemplo mínimo

```css
.barra { display: flex; justify-content: space-between; align-items: center; padding: 16px 32px; }
.barra ul { display: flex; gap: 24px; list-style: none; margin: 0; padding: 0; }
```
Cómo verificarlo: logo a la izquierda, menú a la derecha, centrados en vertical. F12 → icono `flex` junto al elemento dibuja los ejes. Para practicar: Flexbox Froggy (24 niveles).

## Errores encontrados

- Poner `display: flex` en los hijos en vez de en el contenedor.
- Confundir los ejes: con `flex-direction: column`, `justify-content` pasa a ser vertical.

## Cuándo usarlo frente a alternativas

- Flexbox para componentes en una dimensión (menús, barras, tarjetas por dentro); [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/CSS-Grid|Grid]] para la estructura de la página.

En Figma, el *Auto layout* (Shift + A) con dirección y *Gap* es el mismo modelo: un menú en fila con hueco de 24 px se traduce a `display: flex; gap: 24px;`.

## Preguntas de repaso
¿Qué propiedad de Flexbox reparte en el eje principal y cuál alinea en el transversal?;;`justify-content` en el principal; `align-items` en el transversal.
Tres declaraciones para centrar un hijo en horizontal y vertical;;`display: flex; justify-content: center; align-items: center;`

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/CSS-Grid|CSS Grid]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Display|Display (UT02)]]
- Fuente: temario de la UT1, «Flexbox: colocar en una dirección»; diapositivas, 22
