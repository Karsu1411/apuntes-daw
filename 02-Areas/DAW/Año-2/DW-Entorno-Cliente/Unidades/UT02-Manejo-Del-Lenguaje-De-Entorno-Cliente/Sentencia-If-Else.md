---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut02-manejo-del-lenguaje-de-entorno-cliente
estado: activo
fecha: 2026-11-21
resumen: "if ejecuta su bloque si la condición es verdadera y else si es falsa; la condición va entre paréntesis y el bloque entre llaves"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD2_RA2 Manejo del lenguaje de entorno cliente: apuntes «DWEC · UD2 · RA2» (versión ampliada), tema 5"
aliases: ["if else (JavaScript)"]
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

# if / else

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/_MOC|UT02 — Manejo del lenguaje de entorno cliente]]

## Concepto

`if` ejecuta su bloque **si** la condición es verdadera; `else`, si es falsa. La condición va **entre paréntesis** y el bloque **entre llaves** (no por indentación, como en Python).

## Sintaxis

```js
if (condicion) {
  // si es verdadera
} else {
  // si es falsa
}
```

## Ejemplo mínimo

```js
const edad = Number("17");
if (edad >= 18) {
  console.log("Mayor de edad");
} else {
  console.log("Menor de edad");
}
```
Salida: `Menor de edad`.

## Errores encontrados

- `if (edad = 18)`: asignación.
- Olvidar las llaves con dos sentencias: solo la primera queda dentro del `if`.

## Cuándo usarlo frente a alternativas

- Dos caminos: `if/else`; varios rangos: [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Else-If|else if]]; un valor sencillo: [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Operador-Ternario|ternario]].

## Preguntas de repaso
¿Qué delimita el bloque de un `if` en JavaScript y en Python?;;En JavaScript, las llaves `{ }` (y la condición entre paréntesis); en Python, la indentación.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Else-If|else if]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Switch|switch]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Sentencia-If-Else|if / else (Python)]]
