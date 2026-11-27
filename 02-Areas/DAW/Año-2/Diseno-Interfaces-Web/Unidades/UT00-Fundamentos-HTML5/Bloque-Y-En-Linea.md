---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut00-fundamentos-html5
estado: activo
fecha: 2026-11-21
resumen: "El bloque ocupa todo el ancho y empieza en línea nueva (p, div, ul, table); el elemento en línea ocupa lo que su contenido y va en la frase (a, span, strong, img); div y span solo agrupan"
fuente: "Aula virtual de DIW (Helena Corroto), UT0 - HTML: temario «UT0 · Fundamentos de HTML5» y diapositivas, apartado 0.2"
aliases: ["Bloque e inline (HTML)"]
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

# Elementos de bloque y en línea

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/_MOC|UT00 — Fundamentos de HTML5]]

## Concepto

Un elemento de **bloque** ocupa todo el ancho y empieza en línea nueva (`p`, `div`, `ul`, `table`, `h1`). Uno **en línea** ocupa lo que su contenido y va dentro de la frase (`a`, `span`, `strong`, `img`). `div` (bloque) y `span` (en línea) no significan nada: solo **agrupan** para dar estilo después. Es la base del [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Display|display]] y del modelo de caja.

## Sintaxis

```html
<div class="tarjeta">            <!-- bloque: agrupa -->
    <p>Precio: <span class="precio">2,20 €</span></p>   <!-- span: en línea -->
</div>
```

## Ejemplo mínimo

```html
<p>Uno</p><p>Dos</p>
<span>Tres</span><span>Cuatro</span>
```
Cómo verificarlo: Uno y Dos salen en líneas distintas; Tres y Cuatro, seguidos. En F12, al pasar por cada uno se ve el ancho que ocupa.

## Errores encontrados

- **`div` para todo** ("divitis"): si hay una etiqueta con significado (`nav`, `article`, `section`), va esa.
- Un bloque dentro de un elemento en línea (`<span><p>…</p></span>`): no válido.

## Cuándo usarlo frente a alternativas

- `div`/`span` solo cuando ninguna [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Etiquetas-Semanticas|etiqueta semántica]] encaja y hace falta un gancho para CSS.

## Preguntas de repaso
Elemento de bloque frente a elemento en línea;;El de bloque ocupa todo el ancho y empieza en línea nueva; el de línea ocupa lo que su contenido y sigue dentro de la frase.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Etiquetas-Semanticas|Etiquetas semánticas]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Etiquetas-De-Texto|Etiquetas de texto]]
