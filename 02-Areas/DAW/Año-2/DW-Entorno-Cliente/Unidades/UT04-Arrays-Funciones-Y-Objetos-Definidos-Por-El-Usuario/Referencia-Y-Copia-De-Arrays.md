---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut04-arrays-funciones-y-objetos-definidos-por-el-usuario
estado: activo
fecha: 2026-11-27
resumen: "b = a no copia el array: las dos variables apuntan al mismo; a.slice() hace una copia superficial, suficiente con números y textos pero no con arrays anidados"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD4_RA4 Arrays, funciones y objetos definidos por el usuario: Tema 02 «Arrays y colecciones», 2 «Referencias y copias» y ejemplo 11"
aliases: ["Referencia y copia de arrays (JavaScript)"]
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

# Referencia y copia de arrays

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/_MOC|UT04 — Arrays, funciones y objetos definidos por el usuario]]

## Concepto

Una variable no guarda el array en sí, sino una **referencia** a él. Por eso `b = a` no copia nada: las dos variables apuntan al mismo array y un cambio por una se ve por la otra. `slice()` crea un array nuevo (**copia superficial**): basta con números y textos, pero los arrays de dentro siguen compartidos.

## Sintaxis

```js
const alias = original;           // misma referencia: NO es copia
const copia = original.slice();   // array nuevo (copia superficial)
alias === original;               // true: el mismo array
copia === original;               // false: otro array
```

## Ejemplo mínimo

```js
const original = [10, 20, 30];
const alias = original;
alias[0] = 99;
const copia = original.slice();
copia[1] = 77;
console.log(original, copia, alias === original, copia === original);
const estantes = [[10, 5], [8, 3]];
const copiaEstantes = estantes.slice();
copiaEstantes[0][0] = 0;
console.log(estantes[0]);
```
Salida: `[ 99, 20, 30 ] [ 99, 77, 30 ] true false`: el cambio por `alias` llega al original; el de la copia, no. Después `[ 0, 5 ]`: con arrays anidados, la copia superficial comparte las filas.

## Errores encontrados

- Copiar con `b = a` (errores frecuentes del Tema 2): ambas variables apuntan al mismo array.
- Una función que recibe un array y lo modifica (`push`, `splice`) cambia el del que llama: se pasa la referencia. Si no debe tocarlo, trabajar sobre `lista.slice()`.
- Fiarse de `slice()` con [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Arrays-Multidimensionales|arrays anidados]]: las filas siguen compartidas.

## Cuándo usarlo frente a alternativas

- Copia con `slice()` antes de modificar algo que hay que conservar (inventario original, datos de prueba).
- `[...a]` (spread) hace lo mismo que `a.slice()`; el material lo deja como ampliación.

## Preguntas de repaso
Tras `const b = a; b[0] = 1;`, ¿cambia `a`?;;Sí: `b = a` copia la referencia y ambas apuntan al mismo array. Para copiar valores simples, `a.slice()`

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Slice-Y-Splice|slice y splice]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Composicion-De-Funciones|Componer funciones (funciones puras)]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Arrays-Multidimensionales|Arrays multidimensionales]]
- Fuente: Tema 2, «Referencias y copias», Tema 2, ejemplo 11, Tema 2, ejercicio 11
