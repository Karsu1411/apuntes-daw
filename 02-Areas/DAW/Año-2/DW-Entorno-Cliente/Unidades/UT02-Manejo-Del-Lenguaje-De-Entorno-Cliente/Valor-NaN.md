---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut02-manejo-del-lenguaje-de-entorno-cliente
estado: activo
fecha: 2026-11-21
resumen: "NaN (Not a Number) es el resultado numérico no válido, de tipo number; no es igual ni a sí mismo, así que se comprueba con Number.isNaN()"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD2_RA2 Manejo del lenguaje de entorno cliente: apuntes «DWEC · UD2 · RA2» (versión ampliada), tema 4"
aliases: ["NaN (JavaScript)"]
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

# NaN

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/_MOC|UT02 — Manejo del lenguaje de entorno cliente]]

## Concepto

`NaN` (*Not a Number*) es lo que da una operación o conversión numérica no válida (`Number("hola")`). Es de tipo `number` y **no es igual a nada, ni a sí mismo**: `NaN === NaN` es `false`. Se comprueba con `Number.isNaN(valor)`.

## Sintaxis

```js
Number("hola")               // NaN
typeof NaN                   // "number"
NaN === NaN                  // false
Number.isNaN(Number("hola")) // true
```

## Ejemplo mínimo

```js
const n = Number("hola");
console.log(n, n === NaN, Number.isNaN(n));
```
Salida: `NaN false true`.

## Errores encontrados

- `if (valor === NaN)`: nunca se cumple.
- `isNaN("hola")` (la global, sin `Number.`) convierte antes y da `true` con cualquier texto; mejor `Number.isNaN`.

## Cuándo usarlo frente a alternativas

- Siempre después de convertir un dato externo, antes de calcular.

## Preguntas de repaso
¿Qué es `NaN` y cómo se comprueba?;;"Not a Number": resultado numérico no válido, de tipo number. Se comprueba con `Number.isNaN(valor)` (no con `=== NaN`).

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Conversion-De-Tipos|Conversión de tipos]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Operador-Typeof|typeof]]
