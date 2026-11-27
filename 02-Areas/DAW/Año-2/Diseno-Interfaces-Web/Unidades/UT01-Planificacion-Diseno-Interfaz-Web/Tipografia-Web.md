---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut01-planificacion-diseno-interfaz-web
estado: activo
fecha: 2026-11-21
resumen: "Sans-serif para leer en pantalla, unos 16 px, interlineado 1,4-1,6, líneas de 45 a 75 caracteres, alineado a la izquierda y máximo dos familias; fuentes del sistema o de Google Fonts con pila y genérico al final"
fuente: "Aula virtual de DIW (Helena Corroto), Tema 1: temario «UT1 · Planificación y diseño de la interfaz web» y diapositivas, apartado 1.3; los porqués, de la guía de estudio «UT1 · el porqué del diseño» (chat con Claude, 2026-10-30)"
aliases: ["Tipografía (DIW)"]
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

# Tipografía web

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/_MOC|UT01 — Planificación y diseño de la interfaz web]]

## Concepto

**Familia** (Arial) frente a **fuente** (una variante: peso y estilo; peso de 100 a 900, 400 normal y 700 negrita). Tipos: **serif** (con remates; títulos, estilo editorial), **sans-serif** (sin remates; la más segura en pantalla, porque a tamaño pequeño sus formas limpias se leen mejor), **monoespaciada** (código) y decorativa (solo logos o titulares). Legibilidad: unos **16 px**, interlineado **1,4–1,6**, líneas de **45–75 caracteres**, texto a la izquierda (no justificado), **máximo 2 familias** y mayúsculas solo en textos muy cortos.

*[imagen no publicada]*

## Sintaxis

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/estilos.css">
```
```css
body { font-family: 'Roboto', Arial, sans-serif; font-size: 1rem; line-height: 1.5; }
p    { max-width: 65ch; }
```

## Ejemplo mínimo

El CSS de arriba sobre un párrafo largo; prueba `max-width: 140ch` y `65ch`.

Cómo verificarlo: con 140 caracteres el ojo se pierde al buscar el principio de la línea siguiente; con 65 se lee de seguido.

## Errores encontrados

- **Pila de fuentes sin genérico al final:** si la fuente no carga, sale cualquiera.
- Texto justificado: "ríos" blancos entre palabras.
- Tres o más familias en la misma web.
- Olvidar que las tipografías tienen licencia (Google Fonts: libre).

## Cuándo usarlo frente a alternativas

- Fuentes del sistema (Arial, Verdana, Georgia) si importa la velocidad; fuentes web (WOFF2) si hacen falta para la marca.

Tamaños de partida de la práctica: h1 40 px Bold, h2 32 px Bold, h3 24 px SemiBold y párrafo 16 px Regular con altura de línea de 24 px.

## Preguntas de repaso
Cuatro cifras de legibilidad del texto en pantalla;;Unos 16 px, interlineado 1,4-1,6, líneas de 45 a 75 caracteres y máximo 2 familias.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/Guia-De-Estilo|Guía de estilo]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Propiedades-De-Texto|Propiedades de texto (UT02)]]
- Fuente: temario de la UT1, «1.3 Tipografía web e iconografía»; diapositivas, 26
- Guía Figma de la práctica: «Paso 4 · Las tipografías»
