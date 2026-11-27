---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut02-estilos-con-css
estado: activo
fecha: 2026-11-21
resumen: "Una hoja externa en seis secciones comentadas (variables, base, estructura, componentes, utilidades, responsive); clases y selectores cortos, variables, rem y %, nada de estilos en línea, id ni !important"
fuente: "Aula virtual de DIW (Helena Corroto), UT2 Estilos con CSS, diapositivas de los apartados 2.7 a 2.12, apartado 2.7"
aliases: ["Buenas prácticas de CSS"]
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

# Organización del CSS y buenas prácticas

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/_MOC|UT02 — Estilos con CSS]]

## Concepto

Un `estilos.css` mantenible es **una hoja externa organizada por secciones** comentadas, en este orden: 1) **variables** (la guía de estilo en `:root`), 2) **base** (reset, `body`, tipografía, enlaces), 3) **estructura** (rejilla de la página, cabecera, pie), 4) **componentes** (menú, tarjetas, botones, tabla), 5) **utilidades** (`.oculto`, `.centrado`) y 6) **responsive** (las media queries, al final para ganar la cascada).

## Sintaxis

```css
/* ===== 1. VARIABLES ===== */
:root { --color-primario: #6F4E37; --espacio: 8px; }
/* ===== 2. BASE ===== */
*, *::before, *::after { box-sizing: border-box; }
body { font-family: "Open Sans", sans-serif; }
/* ===== 3. ESTRUCTURA ===== */
/* ===== 4. COMPONENTES ===== */
/* ===== 5. UTILIDADES ===== */
.oculto { display: none; }
/* ===== 6. RESPONSIVE ===== */
@media (min-width: 768px) { … }
```

| Haz | Evita |
|---|---|
| Una hoja externa por secciones | Estilos en línea y CSS sin orden |
| Clases para dar estilo | Usar id para estilizar |
| Selectores cortos (`.tarjeta p`) | Selectores larguísimos |
| Variables para colores y espacios | Repetir el mismo color 40 veces |
| `rem` y `%` | Todo en `px` |
| Comentar las secciones | `!important` por todas partes |

## Ejemplo mínimo

Parte de un CSS "caótico" con colores repetidos y clases `.rojo` y `.caja2`: pasa los colores a variables, renombra las clases (en VS Code, F2 renombra el símbolo) y reordena en las seis secciones.

Cómo verificarlo: la web se ve **exactamente igual** que antes; has mejorado el código sin cambiar el aspecto.

## Errores encontrados

- Media queries repartidas por el archivo o al principio: alguna regla posterior las pisa.
- Refactorizar cambiando el aspecto sin querer: comparar con una captura antes y después.

## Cuándo usarlo frente a alternativas

- Siempre en el CSS propio; con [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Sass-Parciales-Mixins-Y-Funciones|Sass]], cada sección pasa a ser un archivo parcial.

## Preguntas de repaso
Las seis secciones recomendadas de `estilos.css`, en orden;;Variables, base, estructura, componentes, utilidades y responsive (las media queries al final).

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Nombrar-Clases-Y-BEM|Nombrar clases y BEM]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Variables-CSS|Variables CSS]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Guia-De-Estilo-Viva|Guía de estilo viva]]
- Fuente: diapositivas de la UT2, apartados 2.7 a 2.12, 7, 8
