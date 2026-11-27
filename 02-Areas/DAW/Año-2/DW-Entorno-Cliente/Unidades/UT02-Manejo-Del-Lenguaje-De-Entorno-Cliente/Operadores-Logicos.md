---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut02-manejo-del-lenguaje-de-entorno-cliente
estado: activo
fecha: 2026-11-21
resumen: "&& exige que se cumplan las dos, || que se cumpla una y ! invierte; con comparaciones dan true o false, aunque en general devuelven uno de los operandos"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD2_RA2 Manejo del lenguaje de entorno cliente: apuntes «DWEC · UD2 · RA2» (versión ampliada), tema 3"
aliases: ["&& || ! (JavaScript)"]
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

# Operadores lógicos

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/_MOC|UT02 — Manejo del lenguaje de entorno cliente]]

## Concepto

`&&` (y): deben cumplirse las dos condiciones. `||` (o): basta una. `!` (no): invierte. Con comparaciones (`nota >= 5 && entregas >= 2`) el resultado es `true` o `false`, que es el nivel de clase. Matiz real: `&&` y `||` devuelven **uno de los operandos** (`0 || "def"` → `"def"`), lo que se usa para valores por defecto.

## Sintaxis

```js
edad >= 18 && activo        // las dos
esAdmin || esProfesor       // una basta
!(7 % 2 === 0)              // true: 7 no es par
```

## Ejemplo mínimo

```js
console.log(10 > 5 && 2 === "2", 10 > 5 || 2 === "2", !(7 % 2 === 0));
console.log(0 || "por defecto", "a" && "b");
```
Salida: `false true true` y `por defecto b`.

## Errores encontrados

- Escribir `edad >= 18 and activo` (de Python): en JavaScript es `&&`.
- `if (x === 1 || 2)`: el `2` siempre es verdadero; va `x === 1 || x === 2`.

## Cuándo usarlo frente a alternativas

- Condiciones compuestas en `if` y en bucles; `||` para dar un valor por defecto.

## Preguntas de repaso
¿Qué dan `10 > 5 && 2 === "2"` y `10 > 5 || 2 === "2"`?;;`false` (la segunda es falsa) y `true` (basta la primera).

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Comparacion-Estricta|Comparación estricta]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Truthy-Y-Falsy|Truthy y falsy]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Operadores-Logicos|Operadores lógicos (Python)]]
