---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut02-estilos-con-css
estado: activo
fecha: 2026-11-21
resumen: "@media (condición) { reglas } aplica CSS solo si la pantalla cumple: min-width (desde ese ancho), max-width (hasta), and, orientation, prefers-color-scheme, print; los breakpoints se ponen donde se rompe el diseño"
fuente: "Aula virtual de DIW (Helena Corroto), UT2 Estilos con CSS, diapositivas de los apartados 2.7 a 2.12, apartado 2.9"
aliases: ["Media queries (CSS)"]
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

# Media queries y puntos de ruptura

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/_MOC|UT02 — Estilos con CSS]]

## Concepto

Una **media query** son reglas que solo se aplican cuando se cumple una condición. Es el tercer ingrediente del responsive (con el [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Viewport|viewport]] y los elementos flexibles: `%`, `fr`, `max-width`, `rem`, Flexbox y Grid). Un **punto de ruptura** (*breakpoint*) es el ancho donde el diseño cambia: se ponen donde se rompe tu diseño, no según modelos de móvil. Los habituales (Bootstrap): 576, 768, 992, 1200 y 1400 px.

*[imagen no publicada]*
*[imagen no publicada]*

## Sintaxis

```css
@media (min-width: 768px) { nav ul { display: flex; } }   /* 768 px o MÁS */
@media (max-width: 767px) { nav ul { display: block; } }  /* 767 px o MENOS */
@media (min-width: 768px) and (max-width: 991px) { … }   /* entre los dos */
@media (orientation: landscape) { … }
@media (prefers-color-scheme: dark) { … }
@media print { … }
```

## Ejemplo mínimo

```css
.tarjetas { display: grid; gap: 16px; }
@media (min-width: 768px) { .tarjetas { grid-template-columns: repeat(2, 1fr); } }
@media (min-width: 992px) { .tarjetas { grid-template-columns: repeat(3, 1fr); } }
```
Cómo verificarlo: con la barra de dispositivos en "Responsive", arrastra el borde: 1, 2 y 3 columnas en 767, 768 y 992 px. En cada breakpoint: ¿hay scroll horizontal?, ¿se lee?, ¿se puede pulsar?

## Errores encontrados

- **Media queries al principio del CSS:** una regla normal posterior con la misma especificidad las pisa. Van al final.
- Breakpoints por modelo de móvil (375, 414...): cambian cada año. Se ponen donde el diseño se rompe.
- Rangos que se solapan o dejan huecos (`max-width: 768px` y `min-width: 768px` coinciden en 768).

## Cuándo usarlo frente a alternativas

- `min-width` con [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Mobile-First|mobile first]] (lo recomendado); `max-width` en diseños antiguos que parten del escritorio.

## Preguntas de repaso
Diferencia entre `min-width: 768px` y `max-width: 767px` en una media query;;`min-width`: desde 768 px hacia arriba. `max-width`: hasta 767 px hacia abajo.
¿Dónde van las media queries en el CSS y por qué?;;Al final: a igualdad de especificidad gana la regla posterior.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Viewport|Viewport]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Mobile-First|Mobile first]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Clamp|Textos fluidos con clamp()]]
- Fuente: diapositivas de la UT2, apartados 2.7 a 2.12, 21, 22, 23
