---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut01-planificacion-diseno-interfaz-web
estado: activo
fecha: 2026-11-21
resumen: "Contraste, Repetición, Alineación y Proximidad (Robin Williams): diferencias que se notan, unidad por repetición, nada al azar y grupos claros; el espacio en blanco también diseña"
fuente: "Aula virtual de DIW (Helena Corroto), Tema 1: temario «UT1 · Planificación y diseño de la interfaz web» y diapositivas, apartado 1.1; los porqués, de la guía de estudio «UT1 · el porqué del diseño» (chat con Claude, 2026-10-30)"
aliases: ["CRAP (diseño)"]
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

# Principios CRAP y espacio en blanco

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/_MOC|UT01 — Planificación y diseño de la interfaz web]]

## Concepto

**CRAP** (Robin Williams) resume cuatro reglas: **Contraste** (si dos cosas son distintas, que se note mucho: una diferencia pequeña parece un error), **Repetición** (repetir colores, tipos y estilos da unidad; es lo que fija la guía de estilo), **Alineación** (nada se coloca al azar, todo se alinea con algo) y **Proximidad** (lo relacionado, junto). El **espacio en blanco** también diseña: separa grupos y deja respirar.

## Sintaxis

```css
:root { --espacio: 8px; }
h2 { font-size: 2rem; font-weight: 700; }          /* contraste claro con el párrafo */
.boton { background: var(--color-acento); }        /* repetición: todos los botones iguales */
.contenedor { max-width: 960px; margin: 0 auto; }  /* alineación con un borde común */
section { margin-bottom: calc(var(--espacio) * 6); }  /* espacio en blanco entre bloques */
```

## Ejemplo mínimo

Compara un `h2` de 18 px con un párrafo de 16 px y otro de 32 px con el mismo párrafo.

Cómo verificarlo: con 18 px parece un error; con 32 px se ve que es un título.

## Errores encontrados

- Diferencias tímidas (dos grises casi iguales, dos tamaños casi iguales).
- Llenar todo el espacio: sin aire, nada destaca.

## Cuándo usarlo frente a alternativas

- Para revisar cualquier diseño: si algo no funciona, suele fallar una de las cuatro.

## Preguntas de repaso
¿Qué significan las siglas CRAP?;;Contraste, Repetición, Alineación y Proximidad.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/Gestalt|Gestalt]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/Guia-De-Estilo|Guía de estilo]]
- Fuente: temario de la UT1, «Cuatro reglas básicas de composición»; diapositivas, 5
