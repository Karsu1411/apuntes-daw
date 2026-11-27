---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut04-arrays-funciones-y-objetos-definidos-por-el-usuario
estado: activo
fecha: 2026-11-27
resumen: "Colección ordenada en una sola variable: [a, b, c]; índices desde 0, length elementos, el último en length - 1; un índice que no existe da undefined; const deja cambiar elementos"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD4_RA4 Arrays, funciones y objetos definidos por el usuario: Tema 02 «Arrays y colecciones», 2 «Un array es una colección», «Posiciones y longitud», «Cambiar los elementos» y ejemplos 1 a 3"
aliases: ["Arrays (JavaScript)"]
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

# Arrays

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/_MOC|UT04 — Arrays, funciones y objetos definidos por el usuario]]

## Concepto

Un **array** guarda varios valores en orden dentro de una sola variable. Cada elemento tiene un **índice** que empieza en **0**; `length` dice cuántos hay. Con `const` no se puede reasignar la variable, pero sí cambiar sus elementos.

## Sintaxis

```js
const productos = ["Teclado", "Ratón", "Monitor"];   // literal de array
productos[0];                        // "Teclado" (primer elemento)
productos.length;                    // 3
productos[productos.length - 1];     // "Monitor" (último)
productos[3];                        // undefined (no existe)
productos[1] = "Ratón inalámbrico";  // modificar por índice
```

## Ejemplo mínimo

```js
const productos = ["Teclado", "Ratón", "Monitor"];
console.log(productos[0], productos[productos.length - 1], productos.length);
console.log(productos[3]);
productos[1] = "Ratón inalámbrico";
console.log(productos);
try {
  productos = ["SSD"];
} catch (e) {
  console.log(e.name + ": " + e.message);
}
```
Salida: `Teclado Monitor 3`, `undefined`, el array con el ratón cambiado y `TypeError: Assignment to constant variable.`: cambiar un elemento vale, reasignar la variable no.

## Errores encontrados

- Empezar a contar en 1: el primer elemento es `[0]` y el último `[length - 1]`, no `[length]` (errores frecuentes del Tema 2).
- Esperar un error al leer fuera de rango: `productos[3]` da `undefined` sin avisar.
- Creer que `const` congela el array: impide `productos = [...]`, no `productos[0] = ...` ni `push`.

## Cuándo usarlo frente a alternativas

- Para varios datos del mismo tipo que se recorren o cuentan (nombres, precios). Para los datos distintos de una misma cosa (nombre, precio y stock de un producto), el Tema 4 usará objetos.

## Preguntas de repaso
En `const a = [10, 20, 30]`, ¿cuál es el último índice y cómo se lee el último elemento sin saber la longitud?;;Índice 2 (`length - 1`); `a[a.length - 1]`
¿Se puede hacer `a[0] = 5` o `a.push(5)` si `a` se declaró con `const`?;;Sí: `const` solo impide reasignar la variable (`a = [...]`, TypeError); los elementos se pueden cambiar

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Push-Pop-Shift-Unshift|push, pop, shift y unshift]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Recorrer-Arrays|Recorrer arrays]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Const-Let-Var|const, let y var]]
- Fuente: Tema 2, «Un array es una colección», Tema 2, «Posiciones y longitud», Tema 2, «Cambiar los elementos», Tema 2, ejemplos 1 a 3
