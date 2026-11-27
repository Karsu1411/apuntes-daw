---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut04-arrays-funciones-y-objetos-definidos-por-el-usuario
estado: activo
fecha: 2026-11-27
resumen: "const f = (a, b) => a + b; sin llaves el return es implícito; con llaves hace falta return o devuelve undefined; un parámetro no necesita paréntesis"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD4_RA4 Arrays, funciones y objetos definidos por el usuario: Tema 01 «Funciones y programación modular», 2 «Diferentes maneras de escribir funciones» y ejemplo 10"
aliases: ["Funciones flecha (JavaScript)"]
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

# Funciones flecha

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/_MOC|UT04 — Arrays, funciones y objetos definidos por el usuario]]

## Concepto

La **función flecha** es una forma breve de escribir una expresión de función. Sin llaves, el valor de la expresión se devuelve solo (**return implícito**); con llaves, el cuerpo funciona como en una función normal y necesita `return`.

## Sintaxis

| Forma | Equivale a |
|---|---|
| `const doble = n => n * 2;` | Un parámetro, sin paréntesis; return implícito |
| `const sumar = (a, b) => a + b;` | Varios parámetros, entre paréntesis |
| `const hola = () => "Hola";` | Sin parámetros: `()` |
| `const triple = n => { return n * 3; };` | Con llaves: `return` explícito |

## Ejemplo mínimo

```js
const doble = n => n * 2;
const triple = n => {
  return n * 3;
};
const sinReturn = n => {
  n * 4;
};
console.log(doble(7), triple(7), sinReturn(7));
```
Salida: `14 21 undefined`: `sinReturn` tiene llaves y ningún `return`.

## Errores encontrados

- Flecha con llaves sin `return`: `n => { n * 2; }` devuelve `undefined` (errores frecuentes del Tema 1).
- Devolver un objeto literal sin paréntesis: `() => { total: 5 }` se lee como cuerpo con llaves y da `undefined`; se escribe `() => ({ total: 5 })` (ampliación propia, para el Tema 4).

## Cuándo usarlo frente a alternativas

- Para operaciones de una línea y, sobre todo, como [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Callbacks|callback]] (`aplicar(5, n => n + 10)`); en el Tema 3, con `map` y `filter`.
- Para funciones largas o principales, [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Declarar-Y-Llamar-Funciones|declaración]]: se lee mejor y tiene nombre en los errores.

## Preguntas de repaso
¿Qué devuelve `n => { n * 2; }` y cómo se corrige?;;`undefined`: con llaves hace falta `return` (`n => { return n * 2; }`) o quitar las llaves (`n => n * 2`)

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Expresion-De-Funcion|Expresión de función]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Callbacks|Callbacks]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Return|return]]
- Fuente: Tema 1, «Diferentes maneras de escribir funciones», Tema 1, ejemplo 10, Tema 1, ejercicio 10
