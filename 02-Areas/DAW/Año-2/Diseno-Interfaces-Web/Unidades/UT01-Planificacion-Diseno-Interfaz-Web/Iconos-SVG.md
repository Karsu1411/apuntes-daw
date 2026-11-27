---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut01-planificacion-diseno-interfaz-web
estado: activo
fecha: 2026-11-21
resumen: "Iconos reconocibles, de un mismo estilo, en SVG (nítidos a cualquier tamaño y coloreables con CSS), con texto o aria-label si son ambiguos; favicon con link rel=\"icon\""
fuente: "Aula virtual de DIW (Helena Corroto), Tema 1: temario «UT1 · Planificación y diseño de la interfaz web» y diapositivas, apartado 1.3; los porqués, de la guía de estudio «UT1 · el porqué del diseño» (chat con Claude, 2026-10-30)"
aliases: ["Iconos SVG (DIW)"]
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

# Iconos y favicon

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/_MOC|UT01 — Planificación y diseño de la interfaz web]]

## Concepto

Los iconos tienen que ser **reconocibles**, de **un mismo estilo** y, si son ambiguos, llevar texto o una descripción accesible (`alt` o `aria-label`). En **SVG**: es vectorial, nítido a cualquier tamaño y se puede colorear con CSS. Librerías: Font Awesome, Material Symbols, Bootstrap Icons, Lucide. El **favicon** es el icono de la pestaña.

*[imagen no publicada]*

## Sintaxis

```html
<link rel="icon" href="img/favicon.svg">
<button aria-label="Buscar"><svg aria-hidden="true">…</svg></button>
<a href="carrito.html"><img src="img/carrito.svg" alt=""> Carrito</a>   <!-- con texto: el icono es decorativo -->
```

## Ejemplo mínimo

```html
<svg width="24" height="24" viewBox="0 0 24 24" aria-hidden="true">
  <circle cx="12" cy="12" r="10" fill="currentColor"/>
</svg>
```
Cómo verificarlo: con `currentColor`, el icono toma el `color` del texto que lo rodea; amplía al 400 % y sigue nítido.

## Errores encontrados

- Mezclar iconos de varias librerías (unos rellenos, otros de línea).
- Un botón que es solo un icono, sin `aria-label`: el lector de pantalla dice "botón".
- Iconos en PNG pequeños que se pixelan al ampliar.

- Cambiar *Fill* en un icono de línea: su color está en *Stroke* (o al revés en los rellenos); si no cambia, se selecciona la capa *Vector* de dentro.

## Cuándo usarlo frente a alternativas

- SVG para iconos y logos; imagen de mapa de bits (JPG, WebP) para fotos.

Para un conjunto coherente en Figma: el plugin Iconify con **un solo conjunto** (Lucide o Material Symbols, de licencia libre), todos a 32 × 32 px y del mismo color.

## Preguntas de repaso
¿Por qué los iconos en SVG?;;Es vectorial: nítido a cualquier tamaño y se puede colorear con CSS.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/Tipografia-Web|Tipografía web]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/Guia-De-Estilo|Guía de estilo]]
- Fuente: temario de la UT1, «Iconografía»; diapositivas, 32
- Guía Figma de la práctica: «Paso 5 · Los iconos»
