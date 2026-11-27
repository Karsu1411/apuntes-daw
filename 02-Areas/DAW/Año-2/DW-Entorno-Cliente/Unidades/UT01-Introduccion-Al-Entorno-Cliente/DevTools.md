---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut01-introduccion-al-entorno-cliente
estado: activo
fecha: 2026-11-21
resumen: "Console (errores, avisos y console.log), Elements (DOM actual y estilos), Network (cada recurso con su estado HTTP) y Sources (breakpoints); Live Server sirve los archivos, el JavaScript lo ejecuta el navegador"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD1 — Introducción al entorno cliente (RA1): apuntes «UD1 · Introducción al entorno cliente» y guía de errores frecuentes del examen"
aliases: ["DevTools (JavaScript)"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/javascript, flashcards/dwec]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-codigo]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# DevTools y herramientas de trabajo

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/_MOC|UT01 — Introducción al entorno cliente]]

## Concepto

Las **DevTools** del navegador (F12) permiten observar en vez de adivinar. Cada panel responde a una pregunta distinta. **Live Server** (o `python3 -m http.server`) solo **sirve** los archivos desde un servidor local: el JavaScript lo **ejecuta el navegador**.

## Sintaxis

| Herramienta | Para qué |
|---|---|
| Editor (VS Code) | Escribir y organizar los archivos |
| Live Server | Servir los archivos desde un servidor local |
| Console | Errores de ejecución, avisos y `console.log()`; ejecutar expresiones al momento |
| Elements | El DOM que existe ahora y sus estilos |
| Network | Cada recurso pedido: nombre, estado HTTP, tipo, tamaño y tiempo |
| Sources | Puntos de ruptura y ejecución paso a paso |

## Ejemplo mínimo

```js
console.log("Clic detectado");
console.table([{ cafe: "Espresso", precio: 1.5 }, { cafe: "Capuchino", precio: 2.2 }]);
```
Cómo verificarlo: Console muestra el mensaje y una tabla; en Network, recarga con la pestaña abierta para ver todas las peticiones.

## Errores encontrados

- **Confundir Console (errores de ejecución y mensajes) con Network (peticiones y estados HTTP)** (examen UD1).
- **Atribuir a Live Server la ejecución del código** (examen UD1).

## Cuándo usarlo frente a alternativas

- Network si algo no carga; Console si falla al ejecutarse; Elements para el DOM y los estilos; Sources para seguir la ejecución ([[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/Probar-Y-Depurar|probar y depurar]]).

## Preguntas de repaso
¿Qué hace Live Server y quién ejecuta el JavaScript?;;Live Server sirve los archivos desde un servidor local; el JavaScript lo ejecuta el navegador.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/Probar-Y-Depurar|Probar y depurar]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/DOM|DOM]]
