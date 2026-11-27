---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut04-arrays-funciones-y-objetos-definidos-por-el-usuario
estado: activo
fecha: 2026-11-27
resumen: "push y pop añaden y quitan al final; unshift y shift, al principio; todos cambian el array; push y unshift devuelven la nueva longitud, pop y shift el elemento quitado"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD4_RA4 Arrays, funciones y objetos definidos por el usuario: Tema 02 «Arrays y colecciones», 2 «Cambiar los elementos» y ejemplos 4 y 5"
aliases: ["push, pop, shift y unshift (JavaScript)"]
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

# push, pop, shift y unshift

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/_MOC|UT04 — Arrays, funciones y objetos definidos por el usuario]]

## Concepto

Cuatro métodos para añadir y quitar en los **extremos** de un array. Los cuatro **mutan** el array original; lo que **devuelven** es distinto y es lo que más se pregunta.

## Sintaxis

| Método | Dónde | Qué hace | Devuelve |
|---|---|---|---|
| `a.push(x, y)` | Final | Añade uno o varios | La nueva longitud |
| `a.pop()` | Final | Quita el último | El elemento quitado |
| `a.unshift(x)` | Principio | Añade uno o varios | La nueva longitud |
| `a.shift()` | Principio | Quita el primero | El elemento quitado |

En un array vacío, `pop()` y `shift()` devuelven `undefined`.

## Ejemplo mínimo

```js
const cola = ["Pedido B", "Pedido C"];
console.log(cola.unshift("Pedido A"));
console.log(cola.push("Pedido D"));
console.log(cola.shift(), cola.pop());
console.log(cola);
const vacia = [];
console.log(vacia.pop(), vacia.shift());
```
Salida: `3`, `4` (longitudes), `Pedido A Pedido D` (los quitados), el array con B y C, y `undefined undefined`.

## Errores encontrados

- Confundir lo que devuelven: guardar `const nuevo = a.push(x)` esperando el array y recibir un número (errores frecuentes del Tema 2).
- Llamar a `shift` o `pop` sin comprobar si quedan elementos: el `undefined` sigue adelante sin error.

## Cuándo usarlo frente a alternativas

- Pila (último en entrar, primero en salir): `push` + `pop`. Cola de pedidos (primero en entrar, primero en salir): `push` + `shift`.
- Para quitar o poner en medio, [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Slice-Y-Splice|splice]].

## Preguntas de repaso
¿Qué devuelven `push` y `pop`?;;`push` (y `unshift`) devuelve la nueva longitud; `pop` (y `shift`) devuelve el elemento quitado, o `undefined` si el array está vacío

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Arrays|Arrays]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Slice-Y-Splice|slice y splice]]
- Fuente: Tema 2, «Cambiar los elementos», Tema 2, ejemplo 4, Tema 2, ejemplo 5, Tema 2, chuleta
