---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut04-arrays-funciones-y-objetos-definidos-por-el-usuario
estado: activo
fecha: 2026-11-27
resumen: "return termina la llamada y entrega un valor a quien llama; console.log solo lo muestra; sin return con valor, la función devuelve undefined"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD4_RA4 Arrays, funciones y objetos definidos por el usuario: Tema 01 «Funciones y programación modular», 2 «La salida de una función» y ejemplos 3 y 4"
aliases: ["return (JavaScript)"]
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

# return

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/_MOC|UT04 — Arrays, funciones y objetos definidos por el usuario]]

## Concepto

`return` **termina** la llamada y **entrega** un valor a quien llamó, que puede guardarlo o usarlo en otra operación. `console.log()` solo lo muestra en la consola. Una función sin `return` con valor devuelve `undefined`.

## Sintaxis

```js
function obtenerTotal(p, c) {
  return p * c;              // entrega el valor y sale
}
const total = obtenerTotal(10, 2);   // 20, se puede reutilizar

function totalSeguro(p, c) {
  if (c < 0) return null;    // retorno temprano: sale antes de calcular
  return p * c;
}
```

## Ejemplo mínimo

```js
function mostrarTotal(p, c) {
  console.log(p * c);
}
function obtenerTotal(p, c) {
  return p * c;
}
const a = mostrarTotal(10, 2);
const b = obtenerTotal(10, 2);
console.log(a, b);
```
Salida: Primero `20` (lo imprime `mostrarTotal` por dentro) y después `undefined 20`: `mostrarTotal` no devolvió nada, así que `a` es `undefined`.

## Errores encontrados

- Olvidar `return`: `const resultado = multiplicar(6, 5)` queda en `undefined` aunque la función imprima 30 (Tema 1, ejercicio 5).
- Código después de `return`: no se ejecuta nunca.
- `return` solo en una línea y el valor en la siguiente: JavaScript cierra la instrucción tras `return` y devuelve `undefined` (ampliación propia, no está en el material).

## Cuándo usarlo frente a alternativas

- `return` para todo lo que otra parte del programa vaya a usar; `console.log` solo para mirar o depurar.
- Retorno temprano (`if (...) return null;`) frente a un `if/else` grande: deja el caso normal sin sangrar. Ver [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Validar-Entradas|Validar entradas]].

## Preguntas de repaso
¿Qué devuelve una función que solo hace `console.log` y no tiene `return`?;;`undefined`: `console.log` muestra el valor pero no lo entrega a quien llama

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Declarar-Y-Llamar-Funciones|Declarar y llamar funciones]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Ambito-De-Funcion|Ámbito de una función]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Funciones-Flecha|Funciones flecha]]
- Fuente: Tema 1, «La salida de una función», Tema 1, ejemplo 4
