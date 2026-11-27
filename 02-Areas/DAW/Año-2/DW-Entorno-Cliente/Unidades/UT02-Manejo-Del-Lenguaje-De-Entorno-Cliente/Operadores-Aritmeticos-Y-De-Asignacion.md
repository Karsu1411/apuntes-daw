---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut02-manejo-del-lenguaje-de-entorno-cliente
estado: activo
fecha: 2026-11-21
resumen: "+ - * / % ** devuelven number (con texto, + concatena); = += -= *= /= y ++ -- actualizan la variable; numero % 2 === 0 dice si es par"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD2_RA2 Manejo del lenguaje de entorno cliente: apuntes «DWEC · UD2 · RA2» (versión ampliada), tema 3"
aliases: ["Operadores aritméticos (JavaScript)"]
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

# Operadores aritméticos y de asignación

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/_MOC|UT02 — Manejo del lenguaje de entorno cliente]]

## Concepto

Aritméticos: `+`, `-`, `*`, `/`, `%` (resto) y `**` (potencia); devuelven un number. Ojo: con un texto de por medio, **`+` concatena**, pero `-`, `*` y `/` convierten a número. Asignación: `=` y las abreviadas `+=`, `-=`, `*=`, `/=`, que actualizan la variable; `++` y `--` suman o restan uno.

## Sintaxis

```js
7 % 2        // 1  (resto)
2 ** 3       // 8
let total = 10;
total += 5;  // total = total + 5 → 15
total++;     // 16
numero % 2 === 0   // ¿es par?
```

## Ejemplo mínimo

```js
let x = 3;
x += 2;
x *= 2;
console.log(x, x % 3, "10" + 5, "10" - 5);
```
Salida: `10 1 105 5`.

## Errores encontrados

- `"10" + 5` da `"105"`: el dato de formulario hay que convertirlo antes.
- En JavaScript `/` siempre da decimales: `7 / 2` es `3.5` (no hay `//` como en Python; se usa `Math.floor`).

## Cuándo usarlo frente a alternativas

- Abreviadas (`+=`) en acumuladores; `%` para pares, múltiplos y ciclos.

## Preguntas de repaso
¿Qué devuelven `"10" + 5` y `"10" - 5`?;;`"105"` (con texto, `+` concatena) y `5` (`-` convierte a número).

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Comparacion-Estricta|Comparación estricta]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Acumuladores-Y-Contadores|Acumuladores y contadores]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Operadores-Aritmeticos|Operadores aritméticos (Python)]]
