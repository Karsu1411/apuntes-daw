---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut00-fundamentos-html5
estado: activo
fecha: 2026-11-21
resumen: "ul sin orden, ol con orden (type, start, reversed) y dl con dt y dd; dentro de ul y ol solo li, y la sublista va dentro del li padre; el menú es nav > ul > li > a"
fuente: "Aula virtual de DIW (Helena Corroto), UT0 - HTML: temario «UT0 · Fundamentos de HTML5» y diapositivas, apartado 0.4"
aliases: ["Listas (HTML)"]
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

# Listas

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/_MOC|UT00 — Fundamentos de HTML5]]

## Concepto

`ul` (*unordered list*) es una lista sin orden; `ol`, con orden (`type="A"`, `"a"`, `"I"`, `"i"`; `start="5"` empieza en 5; `reversed` cuenta hacia atrás); `dl` es una lista de definiciones, con `dt` (término) y `dd` (definición). Cada elemento es un `li` (*list item*). Dentro de `ul` y `ol` **solo** puede haber `li`; una sublista va **dentro** del `li` padre. El menú profesional es `nav > ul > li > a`.

## Sintaxis

```html
<ol type="I" start="3">
    <li>Moler el café
        <ul><li>Molienda media</li></ul>   <!-- sublista dentro del li -->
    </li>
    <li>Infusionar</li>
</ol>
<dl>
    <dt>Espresso</dt><dd>Café corto e intenso.</dd>
</dl>
```

## Ejemplo mínimo

```html
<nav>
    <ul>
        <li><a href="index.html">Inicio</a></li>
        <li><a href="carta.html">Carta</a></li>
    </ul>
</nav>
```
Cómo verificarlo: el validador no da "Element `p` not allowed as child of `ul`"; con CSS se convierte en menú horizontal ([[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Estilos-De-Listas|estilos de listas]]).

## Errores encontrados

- **Sublista fuera de su `li`** y **`dt`/`dd` sin `dl`** (errores de la Práctica 1).
- Un `p` o un `a` directamente dentro de un `ul`.

## Cuándo usarlo frente a alternativas

- `ol` cuando el orden importa (pasos, ranking); `ul` cuando no; `dl` para término y definición (glosario, ficha).

## Preguntas de repaso
¿Dónde va una sublista dentro de una lista?;;Dentro del `li` padre, no entre dos `li`: en `ul`/`ol` solo puede haber `li`.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Enlaces-Y-Rutas|Enlaces y rutas]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Etiquetas-Semanticas|Etiquetas semánticas]]
