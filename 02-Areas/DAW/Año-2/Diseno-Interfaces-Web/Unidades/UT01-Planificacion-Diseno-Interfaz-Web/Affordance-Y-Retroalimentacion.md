---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut01-planificacion-diseno-interfaz-web
estado: activo
fecha: 2026-11-21
resumen: "El elemento sugiere cómo se usa (un botón parece un botón) y cada acción tiene respuesta; estados normal, hover, foco, pulsado y deshabilitado; áreas táctiles de 44 × 44 px (24 × 24 mínimo AA)"
fuente: "Aula virtual de DIW (Helena Corroto), Tema 1: temario «UT1 · Planificación y diseño de la interfaz web» y diapositivas, apartado 1.4; los porqués, de la guía de estudio «UT1 · el porqué del diseño» (chat con Claude, 2026-10-30)"
aliases: ["Affordance (DIW)"]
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

# Affordance y retroalimentación

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/_MOC|UT01 — Planificación y diseño de la interfaz web]]

## Concepto

**Affordance** (indicio de uso): el elemento sugiere cómo se usa (un botón parece un botón, un enlace se distingue del texto). **Retroalimentación**: cada acción tiene una respuesta visible. Un botón tiene cinco estados: **normal, hover, foco, pulsado y deshabilitado**; el foco es imprescindible para quien navega con Tab y nunca se elimina. En táctil, área de al menos **44 × 44 px** recomendada (WCAG AA exige **24 × 24 px** como mínimo), porque el dedo es mucho menos preciso que el ratón.

## Sintaxis

```css
.boton          { background: var(--color-acento); min-height: 44px; }
.boton:hover    { background: hsl(30, 89%, 45%); }
.boton:focus    { outline: 3px solid var(--color-texto); }
.boton:active   { transform: scale(0.98); }
.boton:disabled { opacity: 0.5; cursor: not-allowed; }
```

## Ejemplo mínimo

Un `<button class="boton">Reservar</button>` y otro con `disabled`, con el CSS de arriba.

Cómo verificarlo: recórrelos con Tab (foco visible), pasa el ratón (hover) y pulsa (se hunde); el deshabilitado no responde.

## Errores encontrados

- `outline: none` sin alternativa.
- Enlaces del mismo color que el texto y sin subrayado: no parecen enlaces.
- Botones táctiles pequeños y pegados entre sí.

## Cuándo usarlo frente a alternativas

- En la guía de estilo, todos los componentes con sus cinco estados.

## Preguntas de repaso
Cinco estados de un botón que debe recoger la guía de estilo;;Normal, hover, foco, pulsado y deshabilitado.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/Leyes-De-Fitts-Hick-Y-Jakob|Leyes de Fitts, Hick y Jakob]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/Guia-De-Estilo|Guía de estilo]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Estados-De-Enlace|Estados de enlace (UT02)]]
- Fuente: temario de la UT1, «Affordance y retroalimentación»; diapositivas, 35
- Guía Figma de la práctica: «Paso 6 · El botón principal en 4 estados»
