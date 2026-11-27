---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut04-arrays-funciones-y-objetos-definidos-por-el-usuario
estado: activo
fecha: 2026-11-27
resumen: "Arrays dentro de arrays para filas y columnas: m[fila][columna], ambos desde 0; se recorren con un bucle dentro de otro; ampliación en el material"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD4_RA4 Arrays, funciones y objetos definidos por el usuario: Tema 02 «Arrays y colecciones», ejemplo 13 (ampliación)"
aliases: ["Arrays multidimensionales (JavaScript)"]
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

# Arrays multidimensionales

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/_MOC|UT04 — Arrays, funciones y objetos definidos por el usuario]]

## Concepto

Un **array multidimensional** tiene arrays como elementos: sirve para filas y columnas (estantes y huecos, una tabla). El primer índice elige la fila y el segundo, la columna. El material lo marca como **ampliación**: no hace falta para los ejercicios esenciales.

## Sintaxis

```js
const estantes = [[10, 5], [8, 3]];   // 2 filas × 2 columnas
estantes[0][1];                       // 5: fila 0, columna 1
estantes.length;                      // 2 filas
estantes[0].length;                   // 2 columnas en la fila 0
```

## Ejemplo mínimo

```js
const estantes = [[10, 5], [8, 3]];
console.log(estantes[0][1], estantes[1][0]);
let total = 0;
for (const fila of estantes) {
  for (const unidades of fila) {
    total += unidades;
  }
}
const ultimaFila = estantes[estantes.length - 1];
console.log(total, ultimaFila[ultimaFila.length - 1]);
```
Salida: `5 8`, y luego `26 3`: la suma de todo y el último valor de la última fila.

## Errores encontrados

- Invertir los índices: `m[columna][fila]` lee otro dato o `undefined`.
- Copiarlo con `slice()` y creer que es independiente: ver [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Referencia-Y-Copia-De-Arrays|Referencia y copia]].

## Cuándo usarlo frente a alternativas

- Para datos que de verdad son una tabla del mismo tipo. Para un producto con nombre, precio y stock, mejor arrays de objetos (Tema 4) que una fila de datos mezclados.

## Preguntas de repaso
¿Cómo se lee el segundo valor de la primera fila de `m`?;;`m[0][1]`: el primer índice es la fila y el segundo la columna, los dos desde 0

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Arrays|Arrays]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Recorrer-Arrays|Recorrer arrays]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Referencia-Y-Copia-De-Arrays|Referencia y copia de arrays]]
- Fuente: Tema 2, ejemplo 13
