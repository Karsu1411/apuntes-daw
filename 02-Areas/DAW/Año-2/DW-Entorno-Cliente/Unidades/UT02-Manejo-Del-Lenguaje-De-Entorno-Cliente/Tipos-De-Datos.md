---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut02-manejo-del-lenguaje-de-entorno-cliente
estado: activo
fecha: 2026-11-21
resumen: "number, string, boolean, undefined y null (además bigint y symbol); el tipo lo tiene el valor, no la variable: tipado dinámico"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD2_RA2 Manejo del lenguaje de entorno cliente: apuntes «DWEC · UD2 · RA2» (versión ampliada), tema 2"
aliases: ["Tipos de datos (JavaScript)"]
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

# Tipos de datos

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/_MOC|UT02 — Manejo del lenguaje de entorno cliente]]

## Concepto

En JavaScript el tipo lo tiene el **valor**, no la variable: **tipado dinámico** (`let dato = 5;` puede pasar a `dato = "cinco";`). Tipos primitivos de la unidad: **number** (enteros y decimales), **string** (comillas simples, dobles o invertidas), **boolean**, **undefined** (variable sin valor asignado) y **null** (ausencia intencionada de valor). `bigint` y `symbol` existen pero no entran.

## Sintaxis

| Tipo | Ejemplo | `typeof` |
|---|---|---|
| number | `18`, `19.95` | `"number"` |
| string | `"DAW2"`, `'DAW2'`, `` `DAW2` `` | `"string"` |
| boolean | `true`, `false` | `"boolean"` |
| undefined | `let x;` | `"undefined"` |
| null | `let x = null;` | `"object"` (rareza histórica) |

## Ejemplo mínimo

```js
let dato = 5;
console.log(typeof dato);
dato = "cinco";
console.log(typeof dato);
let sinValor;
console.log(sinValor, typeof null);
```
Salida: `number`, `string` y `undefined object`.

## Errores encontrados

- Creer que `"25"` es un número: es texto ([[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Conversion-De-Tipos|conversión de tipos]]).
- Confundir `undefined` (no se ha asignado) con `null` (se dejó vacío a propósito).

## Cuándo usarlo frente a alternativas

- Comprobar el tipo con [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Operador-Typeof|typeof]] cuando el dato viene de fuera (formulario, URL).

## Preguntas de repaso
Tipado dinámico;;;El tipo lo tiene el valor, no la variable: `let dato = 5;` puede pasar después a `dato = "cinco";`.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Operador-Typeof|typeof]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Conversion-De-Tipos|Conversión de tipos]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Tipos-De-Datos|Tipos de datos (Python)]]
