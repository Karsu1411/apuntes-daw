---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut02-manejo-del-lenguaje-de-entorno-cliente
estado: activo
fecha: 2026-11-21
resumen: "= asigna; === y !== comparan valor y tipo; == convierte antes de comparar (\"5\" == 5 es true), por eso no se usa; > < >= <= devuelven boolean"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD2_RA2 Manejo del lenguaje de entorno cliente: apuntes «DWEC · UD2 · RA2» (versión ampliada), tema 3"
aliases: ["=== (JavaScript)"]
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

# Comparación estricta

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/_MOC|UT02 — Manejo del lenguaje de entorno cliente]]

## Concepto

`=` **asigna**. `===` compara **valor y tipo** (comparación estricta) y `!==` es su negación. `==` convierte los tipos antes de comparar (`"5" == 5` es `true`), lo que da resultados inesperados: no se usa. `>`, `<`, `>=` y `<=` también devuelven un boolean.

## Sintaxis

```js
5 === 5      // true
"5" === 5    // false: string frente a number
"5" == 5     // true: convierte antes (por eso no se usa)
edad >= 18   // true o false
```

## Ejemplo mínimo

```js
const entrada = "18";
console.log(entrada === 18, Number(entrada) === 18, entrada == 18);
```
Salida: `false true true`.

## Errores encontrados

- **`if (edad = 18)`:** asigna en vez de comparar y la condición siempre es verdadera.
- Comparar con `==` y que `"5" == 5` dé `true` sin querer.

## Cuándo usarlo frente a alternativas

- Siempre `===` y `!==`; convertir antes con `Number()` si los tipos pueden no coincidir.

## Preguntas de repaso
Diferencia entre `=`, `==` y `===`;;`=` asigna; `==` compara convirtiendo tipos; `===` compara valor y tipo. Se usa `===`.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Operadores-Logicos|Operadores lógicos]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Conversion-De-Tipos|Conversión de tipos]]
