---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut02-estilos-con-css
estado: activo
fecha: 2026-11-21
resumen: "Todo elemento es una caja: contenido, padding (relleno), border y margin (separación); con box-sizing: border-box el width incluye padding y borde; margin: 0 auto centra"
fuente: "Aula virtual de DIW (Helena Corroto), UT2 Estilos con CSS, diapositivas de los apartados 2.1 a 2.6, apartado 2.3"
aliases: ["Modelo de caja (CSS)"]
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

# Modelo de caja

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/_MOC|UT02 — Estilos con CSS]]

## Concepto

Todo elemento es una **caja** con cuatro capas: el **contenido**, el **padding** (relleno entre contenido y borde), el **border** y el **margin** (espacio exterior que lo separa de los demás). Por defecto (`content-box`), `width` es solo el contenido y el ancho total suma padding y borde; con `box-sizing: border-box`, `width` lo incluye todo y es mucho más fácil de calcular.

*[imagen no publicada]*
*[imagen no publicada]*

## Sintaxis

```css
*, *::before, *::after { box-sizing: border-box; }   /* reset recomendado */

margin: 16px;              /* los 4 lados */
margin: 8px 24px;          /* arriba-abajo | izquierda-derecha */
margin: 8px 24px 16px;     /* arriba | laterales | abajo */
margin: 8px 24px 16px 0;   /* arriba | derecha | abajo | izquierda (reloj) */
padding: 16px;             /* igual que margin */
border: 2px solid #6F4E37; /* grosor | estilo | color */
.caja { max-width: 600px; margin: 0 auto; }   /* centrar */
```

## Ejemplo mínimo

```html
<div class="caja">Tarjeta</div>
```
```css
.caja { width: 200px; padding: 20px; border: 5px solid; }
```
Cómo verificarlo: en F12 → Calculado, el ancho total es 250 px (200 + 2·20 + 2·5). Añade `box-sizing: border-box` y pasa a 200 px.

## Errores encontrados

- **`margin: 0 auto` sin ancho:** no centra; hace falta `width` o `max-width`.
- **Colapso de márgenes:** los márgenes verticales de dos elementos seguidos no se suman; se queda el mayor.
- Confundir padding y margin: el padding es el relleno del abrigo (por dentro, coge el fondo); el margin, la distancia con la persona de al lado.

## Cuándo usarlo frente a alternativas

- **padding** para separar el contenido de su propio borde (y que el fondo lo cubra); **margin** para separar cajas entre sí; en Flexbox y Grid, mejor `gap`.

## Preguntas de repaso
Con `width: 200px; padding: 20px; border: 5px`, ¿cuánto mide la caja con `content-box` y con `border-box`?;;`content-box`: 250 px (se suman padding y borde). `border-box`: 200 px (el width ya los incluye).
Orden de los cuatro valores de `margin: 8px 24px 16px 0`;;Arriba, derecha, abajo, izquierda (como las agujas del reloj).

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Display|Display]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Position|Position]]
- Fuente: diapositivas de la UT2, apartados 2.1 a 2.6, 26, 27, 28
- Esquema del modelo de caja: temario de la UT1, «El modelo de caja»
