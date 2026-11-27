---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut02-estilos-con-css
estado: activo
fecha: 2026-11-21
resumen: "static (flujo normal), relative (se mueve desde su sitio), absolute (respecto al padre posicionado), fixed (pegado a la ventana) y sticky (se pega al hacer scroll); z-index decide cuál queda encima"
fuente: "Aula virtual de DIW (Helena Corroto), UT2 Estilos con CSS, diapositivas de los apartados 2.1 a 2.6, apartado 2.3"
aliases: ["position (CSS)"]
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

# Position y z-index

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/_MOC|UT02 — Estilos con CSS]]

## Concepto

`position` saca o ajusta un elemento respecto al flujo normal; con `top`, `right`, `bottom` y `left` se mueve. **static** es el flujo normal; **relative** se mueve desde su sitio y sirve de **referencia**; **absolute** se saca del flujo y se coloca respecto al antepasado posicionado más cercano; **fixed**, respecto a la ventana; **sticky** es normal hasta que, al hacer scroll, se pega al borde. `z-index` decide cuál queda encima (el número más alto) entre elementos posicionados.

*[imagen no publicada]*

## Sintaxis

```css
.tarjeta  { position: relative; }                       /* la referencia */
.etiqueta { position: absolute; top: 16px; right: 16px; }
.subir    { position: fixed; bottom: 24px; right: 24px; }
nav       { position: sticky; top: 0; z-index: 10; }
```

## Ejemplo mínimo

```html
<article class="tarjeta">
  <span class="etiqueta">Novedad</span>
  <h3>Capuchino</h3>
</article>
```
```css
.tarjeta  { position: relative; padding: 24px; border: 1px solid #ccc; }
.etiqueta { position: absolute; top: 8px; right: 8px; background: #F28C28; }
```
Cómo verificarlo: la etiqueta sale en la esquina de la tarjeta. Quita `position: relative` de la tarjeta: se va a la esquina de la página.

## Errores encontrados

- **`absolute` sin padre posicionado:** se coloca respecto a la página entera.
- **`z-index` en un elemento `static`:** no hace nada; solo funciona en elementos posicionados.
- **`sticky` sin `top`:** no se pega.

## Cuándo usarlo frente a alternativas

- `relative` + `absolute` para superponer algo dentro de una caja; `fixed` para un botón "subir" o una barra de cookies; `sticky` para un menú que no se pierde; para maquetar columnas, Flexbox o Grid, no `position`.

## Preguntas de repaso
¿Respecto a qué se coloca un elemento con `position: absolute`?;;Respecto al antepasado posicionado más cercano (`relative`, `absolute`...); si no hay, respecto a la página.
Diferencia entre `fixed` y `sticky`;;`fixed` se pega siempre a la ventana; `sticky` va en el flujo normal y se pega al borde al hacer scroll.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Modelo-De-Caja|Modelo de caja]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Display|Display]]
- Fuente: diapositivas de la UT2, apartados 2.1 a 2.6, 31, 32, 33
