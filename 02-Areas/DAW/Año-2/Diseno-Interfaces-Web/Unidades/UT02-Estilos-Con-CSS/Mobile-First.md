---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut02-estilos-con-css
estado: activo
fecha: 2026-11-21
resumen: "Se escribe primero el CSS del móvil, sin media queries, y se añaden reglas con min-width para pantallas más grandes; obliga a priorizar y el móvil carga menos"
fuente: "Aula virtual de DIW (Helena Corroto), UT2 Estilos con CSS, diapositivas de los apartados 2.7 a 2.12, apartado 2.9"
aliases: ["Mobile first (CSS)"]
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

# Mobile first

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/_MOC|UT02 — Estilos con CSS]]

## Concepto

**Mobile first**: la base del CSS es el **móvil**, sin media queries, y se van **añadiendo** reglas con `min-width` para pantallas más grandes. Obliga a priorizar lo importante y el móvil no aplica reglas que no usa. Lo contrario, **desktop first**, parte del ordenador y reduce con `max-width`: hay que "desmontar" el diseño grande.

*[imagen no publicada]*
*[imagen no publicada]*

## Sintaxis

```css
/* ===== MÓVIL (base, sin media query) ===== */
.tarjetas { display: grid; gap: 16px; }
nav ul    { display: block; }
/* ===== TABLET: desde 768 px ===== */
@media (min-width: 768px) {
  .tarjetas { grid-template-columns: repeat(2, 1fr); }
  nav ul    { display: flex; gap: 24px; }
}
/* ===== ESCRITORIO: desde 992 px ===== */
@media (min-width: 992px) {
  .tarjetas { grid-template-columns: repeat(3, 1fr); }
}
```

## Ejemplo mínimo

El CSS de arriba con seis `<article>` dentro de `.tarjetas` y un `<nav><ul>` de tres enlaces.

Cómo verificarlo: en 360 px, una columna y menú vertical; en 768, dos columnas y menú horizontal; en 992, tres columnas. Pruébalo también en un móvil real.

## Errores encontrados

- Mezclar `min-width` y `max-width` sin plan: reglas que se pisan. En mobile first, solo `min-width`.
- Diseñar primero el escritorio y "encajar" el móvil al final: es desktop first aunque se use `min-width`.

## Cuándo usarlo frente a alternativas

- Siempre en proyectos nuevos; Bootstrap también es mobile first (`col-md-4` vale desde md hacia arriba).

## Preguntas de repaso
¿Qué es mobile first y qué media queries usa?;;Escribir primero el CSS del móvil sin media queries y añadir reglas con `min-width` para pantallas más grandes.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Media-Queries|Media queries]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Bootstrap-Rejilla|Bootstrap: rejilla]]
- Fuente: diapositivas de la UT2, apartados 2.7 a 2.12, 24, 25, 26
