---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut00-fundamentos-html5
estado: activo
fecha: 2026-11-21
resumen: "lang en html, alt en toda imagen, un h1 y encabezados en orden, etiquetas semánticas, enlaces que dicen a dónde llevan, label en cada campo, tablas con caption y th, y validador sin errores"
fuente: "Aula virtual de DIW (Helena Corroto), UT0 - HTML: temario «UT0 · Fundamentos de HTML5» y diapositivas, apartado 0.8"
aliases: ["Accesibilidad mínima (HTML)"]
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

# Accesibilidad básica en HTML

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/_MOC|UT00 — Fundamentos de HTML5]]

## Concepto

La accesibilidad empieza en el HTML. Lista mínima del temario, que se cumple desde la primera página; se estudia a fondo en la UT5 (RA5). Una página bien marcada se entiende igual sin estilos, con un lector de pantalla o desde un buscador.

## Sintaxis

- `lang="es"` en `html`.
- `alt` en todas las imágenes (vacío si son decorativas).
- Un solo `h1` y encabezados en orden, sin saltos.
- Etiquetas semánticas: `header`, `nav`, `main`, `footer`.
- Textos de enlace que dicen a dónde llevan (nada de "pincha aquí").
- `label` asociado a cada campo con `for` e `id`.
- Tablas de datos con `caption` y `th`.
- Validador del W3C sin errores.

## Ejemplo mínimo

Recorre una página tuya solo con el teclado (Tab y Mayús + Tab) y con la lista de arriba al lado.

Cómo verificarlo: cada enlace y campo se alcanza, se ve dónde está el foco y se entiende sin ver la página (prueba con Orca, el lector de pantalla de Linux).

## Errores encontrados

- Dejar la accesibilidad "para el final": cuesta mucho más rehacer que hacerlo bien desde el principio.

## Cuándo usarlo frente a alternativas

- Siempre; es parte de "terminado" igual que pasar el validador.

## Preguntas de repaso
Cinco puntos de la lista mínima de accesibilidad en HTML;;`lang`, `alt` en las imágenes, un `h1` y encabezados en orden, `label` con `for` en cada campo, enlaces que dicen a dónde llevan (y tablas con `caption` y `th`).

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Etiquetas-Semanticas|Etiquetas semánticas]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Imagenes-HTML|Imágenes]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Formularios-HTML|Formularios]]
