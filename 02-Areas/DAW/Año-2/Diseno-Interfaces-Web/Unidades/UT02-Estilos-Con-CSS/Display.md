---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut02-estilos-con-css
estado: activo
fecha: 2026-11-21
resumen: "block ocupa todo el ancho, inline solo su contenido (sin ancho ni alto), inline-block va en línea con ancho y alto, none lo quita; ocultar con display, visibility u opacity no es lo mismo"
fuente: "Aula virtual de DIW (Helena Corroto), UT2 Estilos con CSS, diapositivas de los apartados 2.1 a 2.6, apartado 2.3"
aliases: ["display (CSS)"]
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

# Display y ocultar elementos

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/_MOC|UT02 — Estilos con CSS]]

## Concepto

`display` decide cómo se comporta la caja: **block** ocupa todo el ancho y empieza en línea nueva (admite ancho y alto: `div`, `p`, `h1`); **inline** ocupa solo su contenido y va en la línea (no admite ancho ni alto: `span`, `a`, `strong`); **inline-block** va en línea pero admite ancho, alto y márgenes (botones, iconos); **none** lo quita del todo. Además están `flex` y `grid` (UT1).

## Sintaxis

```css
.boton  { display: inline-block; padding: 12px 24px; }
.oculto { display: none; }
```

| Propiedad | Se ve | Ocupa espacio | Lo leen los lectores de pantalla |
|---|---|---|---|
| `display: none` | No | No | No |
| `visibility: hidden` | No | Sí | No |
| `opacity: 0` | No (transparente) | Sí | Sí |

## Ejemplo mínimo

```html
<p>A <span class="b">B</span> C</p>
```
```css
.b { display: inline-block; width: 60px; background: #FFE9CC; }
```
Cómo verificarlo: B ocupa 60 px sin romper la línea. Cambia a `display: none`, `visibility: hidden` y `opacity: 0` y mira si A y C se juntan.

## Errores encontrados

- **`width` en un `inline`** (un `<a>` o un `<span>`): se ignora. Hace falta `inline-block` o `block`.
- **Ocultar con `opacity: 0`:** sigue siendo pulsable y lo leen los lectores de pantalla. Oculto para todos: `display: none`.

## Cuándo usarlo frente a alternativas

- `inline-block` para enlaces con aspecto de botón; `display: none` para ocultar del todo; `visibility: hidden` si debe conservar su hueco.

## Preguntas de repaso
Diferencia entre `block`, `inline` e `inline-block`;;`block`: todo el ancho, línea nueva, admite ancho y alto. `inline`: en la línea, sin ancho ni alto. `inline-block`: en la línea pero con ancho, alto y márgenes.
`display: none`, `visibility: hidden` y `opacity: 0`: ¿cuál ocupa espacio y cuál lee un lector de pantalla?;;`none`: ni espacio ni lectura. `visibility: hidden`: ocupa espacio, no se lee. `opacity: 0`: ocupa espacio y sí se lee.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Modelo-De-Caja|Modelo de caja]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Estados-De-Enlace|Estados de enlace]]
- Fuente: diapositivas de la UT2, apartados 2.1 a 2.6, 29, 30
