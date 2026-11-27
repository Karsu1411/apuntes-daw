---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut01-planificacion-diseno-interfaz-web
estado: activo
fecha: 2026-11-21
resumen: "WCAG AA: 4,5:1 para texto normal y 3:1 para texto grande, iconos y bordes (escala de 1:1 a 21:1); nunca información solo con color: 1 de cada 12 hombres tiene daltonismo"
fuente: "Aula virtual de DIW (Helena Corroto), Tema 1: temario «UT1 · Planificación y diseño de la interfaz web» y diapositivas, apartado 1.2; los porqués, de la guía de estudio «UT1 · el porqué del diseño» (chat con Claude, 2026-10-30)"
aliases: ["Contraste WCAG"]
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

# Contraste de color y daltonismo

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/_MOC|UT01 — Planificación y diseño de la interfaz web]]

## Concepto

La **razón de contraste** mide la diferencia de **luminosidad** entre texto y fondo, de 1:1 a 21:1. El nivel **AA** de las WCAG exige **4,5:1** para el texto normal y **3:1** para el texto grande (unos 24 px, o 18,7 px en negrita), los iconos y los bordes de los controles. Naranja sobre blanco da 2,5:1: con un acento claro, texto oscuro encima. Además, **nada se comunica solo con color**: aproximadamente 1 de cada 12 hombres tiene algún tipo de daltonismo; un mensaje de estado lleva color, icono y texto.

*[imagen no publicada]*

## Sintaxis

| Elemento | Mínimo AA |
|---|---|
| Texto normal | 4,5:1 |
| Texto grande, iconos, bordes de controles | 3:1 |

## Ejemplo mínimo

En WebAIM Contrast Checker: `#FFFFFF` sobre `#F28C28` (falla) y `#16213E` sobre `#F28C28` (pasa).

Cómo verificarlo: en F12, el selector de color de una propiedad `color` muestra la razón de contraste con su fondo y si pasa AA.

## Errores encontrados

- Texto blanco sobre un acento claro (naranja, amarillo).
- Un error marcado solo en rojo (el borde del campo) sin icono ni texto.
- Texto gris claro sobre blanco "porque queda elegante".

## Cuándo usarlo frente a alternativas

- Comprobar cada pareja texto/fondo de la paleta antes de cerrarla, y otra vez en el modo oscuro.

## Preguntas de repaso
Contraste mínimo AA para texto normal y para texto grande;;4,5:1 para texto normal; 3:1 para texto grande, iconos y bordes de controles.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/Modelos-De-Color|Modelos de color]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/Regla-60-30-10|Regla 60-30-10]]
- Fuente: temario de la UT1, «Contraste y accesibilidad»; diapositivas, 14
- Guía Figma de la práctica: «Paso 3 · Comprobar el contraste»
