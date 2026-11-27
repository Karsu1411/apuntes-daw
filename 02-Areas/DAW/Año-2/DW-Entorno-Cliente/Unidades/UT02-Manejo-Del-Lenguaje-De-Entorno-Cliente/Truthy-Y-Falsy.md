---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut02-manejo-del-lenguaje-de-entorno-cliente
estado: activo
fecha: 2026-11-21
resumen: "En una condición, false, 0, \"\", null, undefined y NaN cuentan como falsos (falsy) y todo lo demás como verdadero (truthy); Boolean() lo muestra"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD2_RA2 Manejo del lenguaje de entorno cliente: apuntes «DWEC · UD2 · RA2» (versión ampliada), tema 4"
aliases: ["Truthy y falsy (JavaScript)"]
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

# Truthy y falsy

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/_MOC|UT02 — Manejo del lenguaje de entorno cliente]]

## Concepto

En una condición, JavaScript convierte cualquier valor a booleano. Son **falsy** (cuentan como falsos): `false`, `0`, `""` (cadena vacía), `null`, `undefined` y `NaN`. Todo lo demás es **truthy**, incluidos `"0"`, `"false"` y `[]`. `Boolean(valor)` muestra cómo se interpreta.

## Sintaxis

```js
Boolean(0)        // false
Boolean("")       // false
Boolean("0")      // true: no está vacía
Boolean([])       // true
if (nombre) { /* ... */ } // entra si nombre no está vacío
```

## Ejemplo mínimo

```js
const valores = [0, "", "0", null, undefined, NaN, [], "hola"];
for (const v of valores) {
  console.log(JSON.stringify(v), Boolean(v));
}
```
Cómo verificarlo: solo `"0"`, `[]` y `"hola"` dan `true` (`JSON.stringify` muestra `NaN` como `null`).

## Errores encontrados

- `if (cantidad)` para comprobar que hay cantidad: con `0` (un valor válido) no entra.
- Creer que `"0"` o `"false"` son falsos: son cadenas no vacías.

## Cuándo usarlo frente a alternativas

- `if (texto)` para "no está vacío"; con números, comparar explícitamente (`cantidad > 0`).

## Preguntas de repaso
¿Cuáles son los seis valores falsy de JavaScript?;;`false`, `0`, `""`, `null`, `undefined` y `NaN`; todo lo demás es truthy (también `"0"` y `[]`).

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Operadores-Logicos|Operadores lógicos]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Conversion-De-Tipos|Conversión de tipos]]
