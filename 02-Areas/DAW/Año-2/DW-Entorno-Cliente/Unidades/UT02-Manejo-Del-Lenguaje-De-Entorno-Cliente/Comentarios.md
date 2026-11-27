---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut02-manejo-del-lenguaje-de-entorno-cliente
estado: activo
fecha: 2026-11-21
resumen: "// para una línea y /* ... */ para un bloque; explican la intención o las decisiones, no lo evidente"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD2_RA2 Manejo del lenguaje de entorno cliente: apuntes «DWEC · UD2 · RA2» (versión ampliada), tema 1 y 7"
aliases: ["Comentarios (JavaScript)"]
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

# Comentarios

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/_MOC|UT02 — Manejo del lenguaje de entorno cliente]]

## Concepto

Un **comentario** es texto que el intérprete ignora: `//` hasta el final de la línea y `/* ... */` para un bloque de varias líneas. Explican **intención o decisiones**, no lo evidente (criterio g del RA2).

## Sintaxis

```js
// Comentario de una línea
/* Comentario
   de bloque */
const IVA = 0.21;   // al final de una línea
```

## Ejemplo mínimo

```js
// De mayor a menor: se entra en la primera condición verdadera
const nota = 7.5;
console.log(nota >= 9 ? "Sobresaliente" : nota >= 7 ? "Notable" : "Otro");
```
Salida: `Notable`.

## Errores encontrados

- `<!-- -->` (de HTML) o `#` (de Python) en un `.js`: error de sintaxis.
- Comentar lo obvio (`i++; // suma 1 a i`).

## Cuándo usarlo frente a alternativas

- Para explicar por qué; para desactivar líneas al depurar, también (Ctrl + / en VS Code).

## Preguntas de repaso
¿Cómo se escriben los comentarios en JavaScript?;;`//` para una línea y `/* ... */` para un bloque.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Sentencias-Y-Expresiones|Sentencias y expresiones]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Comentarios|Comentarios (Python)]]
