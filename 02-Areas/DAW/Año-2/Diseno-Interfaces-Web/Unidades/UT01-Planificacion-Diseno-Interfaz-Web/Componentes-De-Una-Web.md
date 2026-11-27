---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut01-planificacion-diseno-interfaz-web
estado: activo
fecha: 2026-11-21
resumen: "Cabecera, navegación, héroe, contenido, lateral y pie; CTA, tarjetas, formularios, modales y banner de cookies; layouts de una columna, dos columnas o cuadrícula, con lo importante above the fold"
fuente: "Aula virtual de DIW (Helena Corroto), Tema 1: temario «UT1 · Planificación y diseño de la interfaz web» y diapositivas, apartado 1.5; los porqués, de la guía de estudio «UT1 · el porqué del diseño» (chat con Claude, 2026-10-30)"
aliases: ["Componentes de una web (DIW)"]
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

# Componentes de una web

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/_MOC|UT01 — Planificación y diseño de la interfaz web]]

## Concepto

Una web se compone de piezas que se repiten. Las grandes: **cabecera**, **navegación**, **héroe** (bloque grande con titular y botón), **contenido principal**, **lateral** y **pie** (con aviso legal, privacidad y cookies por LSSI y RGPD). Las pequeñas: **CTA** (el botón principal, en color de acento), **tarjeta** (imagen, título, texto breve y botón), formularios, **modal** (sobre la página, fácil de cerrar) y **banner de cookies** (obligatorio con cookies que no son técnicas; aceptar y rechazar igual de fáciles). Lo más importante, *above the fold* (lo que se ve sin hacer scroll).

*[imagen no publicada]*

## Sintaxis

| Componente | Etiqueta | Qué contiene |
|---|---|---|
| Cabecera | `header` | Logo enlazado al inicio, buscador, usuario o carrito |
| Navegación | `nav` | Menú principal |
| Héroe | `section` | Imagen, titular y botón de acción |
| Contenido principal | `main` | Secciones, artículos, tarjetas |
| Lateral | `aside` | Novedades, filtros |
| Pie | `footer` | Contacto, redes, mapa del sitio, textos legales |

## Ejemplo mínimo

Layouts: **una columna** (móviles, *landing pages*), **dos columnas** (contenido y lateral: blogs, periódicos) y **cuadrícula** (productos, galerías, noticias).

Cómo verificarlo: en tu portada, a 1366 × 768, el héroe y el CTA se ven sin hacer scroll.

## Errores encontrados

- Modal sin forma clara de cerrar.
- Banner de cookies con "Aceptar" grande y "Rechazar" escondido (no es legal).
- Pie sin los textos legales.

## Cuándo usarlo frente a alternativas

- Elegir el layout según el contenido: lectura (una o dos columnas) o catálogo (cuadrícula).

## Preguntas de repaso
CTA;;;Call to action: el botón principal de la página ("Reservar", "Comprar"), en el color de acento.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/Tipos-De-Navegacion|Tipos de navegación]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/CSS-Grid|CSS Grid]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/Jerarquia-Visual|Jerarquía visual]]
- Fuente: temario de la UT1, «1.5 Componentes de una interfaz web»; diapositivas, 45
