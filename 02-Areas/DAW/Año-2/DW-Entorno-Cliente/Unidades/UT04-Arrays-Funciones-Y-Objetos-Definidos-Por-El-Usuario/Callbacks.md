---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut04-arrays-funciones-y-objetos-definidos-por-el-usuario
estado: activo
fecha: 2026-11-27
resumen: "Un callback es una función que se pasa como argumento a otra para que la llame; se pasa sin paréntesis (operar(5, doble)), no su resultado (doble(5))"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD4_RA4 Arrays, funciones y objetos definidos por el usuario: Tema 01 «Funciones y programación modular», 2 «Funciones como valores» y ejemplo 11"
aliases: ["Callbacks (JavaScript)"]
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

# Callbacks

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/_MOC|UT04 — Arrays, funciones y objetos definidos por el usuario]]

## Concepto

En JavaScript una función es un valor: se puede pasar a otra función. Esa función recibida es un **callback**: la que la recibe decide cuándo llamarla y con qué datos. Es la base de los métodos de arrays del Tema 3 y de los eventos de la UD5.

## Sintaxis

```js
function aplicar(valor, operacion) {   // operacion: el callback
  return operacion(valor);             // aquí se llama
}
aplicar(5, doble);                     // se pasa la función, sin ()
aplicar(5, n => n + 10);               // o una flecha en el sitio
```

## Ejemplo mínimo

```js
function aplicar(valor, operacion) {
  return operacion(valor);
}
function doble(n) {
  return n * 2;
}
console.log(aplicar(5, doble));
console.log(aplicar(5, n => n + 10));
try {
  aplicar(5, doble(3));
} catch (e) {
  console.log(e.name + ": " + e.message);
}
```
Salida: `10`, `15` y `TypeError: operacion is not a function`: `doble(3)` se ejecuta antes y lo que llega es su resultado, `6`, que no se puede llamar.

## Errores encontrados

- Pasar `callback()` en lugar de `callback` (errores frecuentes del Tema 1): con paréntesis se ejecuta antes y se pasa el resultado. Si no es una función, `TypeError: ... is not a function`.
- Pensar que pasar el nombre ya ejecuta la función: no se ejecuta hasta que la llama quien la recibe.

## Cuándo usarlo frente a alternativas

- Cuando una función hace siempre lo mismo salvo una operación que cambia: esa operación entra como callback en vez de escribir una función por caso.
- Callback con nombre (`doble`) si se reutiliza o es largo; [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Funciones-Flecha|flecha]] en el sitio si es breve y de un solo uso.

## Preguntas de repaso
¿Por qué `aplicar(5, doble(3))` falla y `aplicar(5, doble)` no?;;Con paréntesis se ejecuta `doble(3)` antes y se pasa su resultado (6), que no es una función: TypeError. Sin paréntesis se pasa la función

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Funciones-Flecha|Funciones flecha]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Expresion-De-Funcion|Expresión de función]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Composicion-De-Funciones|Componer funciones]]
- Fuente: Tema 1, «Funciones como valores», Tema 1, ejemplo 11, Tema 1, ejercicio 11
