---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut02-manejo-del-lenguaje-de-entorno-cliente
estado: activo
fecha: 2026-11-21
resumen: "typeof valor devuelve un texto con el tipo: \"number\", \"string\", \"boolean\", \"undefined\"... y \"object\" para null por una rareza histórica"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD2_RA2 Manejo del lenguaje de entorno cliente: apuntes «DWEC · UD2 · RA2» (versión ampliada), tema 2"
aliases: ["typeof (JavaScript)"]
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

# Operador typeof

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/_MOC|UT02 — Manejo del lenguaje de entorno cliente]]

## Concepto

`typeof` devuelve **un texto** con el tipo del valor. Es útil para comprobar qué ha llegado antes de operar. Rareza histórica: `typeof null` es `"object"`; y `typeof NaN` es `"number"`.

## Sintaxis

```js
typeof 25          // "number"
typeof "25"        // "string"
typeof true        // "boolean"
typeof undefined   // "undefined"
typeof null        // "object"
typeof NaN         // "number"
```

## Ejemplo mínimo

```js
const entrada = "25";
if (typeof entrada === "string") {
  console.log("Llega como texto: hay que convertir");
}
```

## Errores encontrados

- Comparar con el tipo sin comillas (`typeof x === string`): `string` sería una variable.
- Usar `typeof` para detectar `null` o `NaN`: no sirve.

## Cuándo usarlo frente a alternativas

- `typeof` para el tipo; `Number.isNaN()` para `NaN`; `=== null` para `null`.

## Preguntas de repaso
¿Qué devuelve `typeof "25"` y por qué importa?;;`"string"`: aunque parezca un número es texto, y `+` concatenaría en vez de sumar.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Tipos-De-Datos|Tipos de datos]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Valor-NaN|NaN]]
