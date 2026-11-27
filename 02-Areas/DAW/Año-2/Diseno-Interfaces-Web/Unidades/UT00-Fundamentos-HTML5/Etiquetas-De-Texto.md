---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut00-fundamentos-html5
estado: activo
fecha: 2026-11-21
resumen: "h1 a h6 por importancia (un solo h1, sin saltar niveles), p para párrafos, br solo en direcciones o poemas, strong y em antes que b e i, mark y small"
fuente: "Aula virtual de DIW (Helena Corroto), UT0 - HTML: temario «UT0 · Fundamentos de HTML5» y diapositivas, apartado 0.2"
aliases: ["Texto en HTML"]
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

# Etiquetas de texto

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/_MOC|UT00 — Fundamentos de HTML5]]

## Concepto

Los encabezados `h1`–`h6` ordenan por **importancia**, como el índice de un libro: un solo `h1` y sin saltar niveles; el tamaño se cambia con CSS. El navegador junta espacios y saltos de línea: se cambia de línea con otro `p`, y `br` solo en direcciones o poemas. `strong` (importancia), `em` (énfasis), `mark` (resaltado) y `small` (letra pequeña legal) **significan** algo; `b` e `i` se ven igual pero no dicen nada a un lector de pantalla. `hr` es una línea separadora.

## Sintaxis

```html
<h1>Café Malasaña</h1>
<h2>Nuestra carta</h2>
<p>Un <strong>buen café</strong> empieza por un <em>buen grano</em>.</p>
<p><mark>Nuevo</mark> cold brew. <small>Precios con IVA.</small></p>
<p>Calle del Pez, 1<br>28004 Madrid</p>
<hr>
```

## Ejemplo mínimo

El HTML de arriba en una página.

Cómo verificarlo: con una extensión de esquema de encabezados (o F12 → Accesibilidad) se ve el índice: `h1` > `h2`, sin saltos.

## Errores encontrados

- Varios `h1`, o un `h4` después de un `h2` (saltar niveles).
- `br` repetidos para separar párrafos: va un `p` nuevo y el espacio con CSS.
- `b` donde el contenido es importante: el lector de pantalla no lo marca.

## Cuándo usarlo frente a alternativas

- `strong` si es importante, `em` si se enfatiza al leer, `mark` si se resalta para el lector (una búsqueda).

## Preguntas de repaso
¿Por qué `strong` y no `b`?;;Porque `strong` significa importancia y el lector de pantalla lo marca; `b` solo pone negrita.
¿Cuántos `main` y cuántos `h1` lleva una página?;;Uno de cada.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Bloque-Y-En-Linea|Bloque y en línea]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Entidades-HTML|Entidades]]
