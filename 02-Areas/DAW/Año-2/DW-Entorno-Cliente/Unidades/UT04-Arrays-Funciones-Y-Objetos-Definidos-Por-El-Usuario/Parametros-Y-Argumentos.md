---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut04-arrays-funciones-y-objetos-definidos-por-el-usuario
estado: activo
fecha: 2026-11-27
resumen: "El parámetro es el nombre-hueco de la definición; el argumento, el valor concreto de la llamada; se emparejan por posición y el que falta vale undefined"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD4_RA4 Arrays, funciones y objetos definidos por el usuario: Tema 01 «Funciones y programación modular», 2 «Leer la sintaxis» y ejemplos 2 y 3"
aliases: ["Parámetros y argumentos (JavaScript)"]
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

# Parámetros y argumentos

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/_MOC|UT04 — Arrays, funciones y objetos definidos por el usuario]]

## Concepto

Un **parámetro** es el nombre que la definición reserva para un dato (`precio` en `function subtotal(precio)`); un **argumento** es el valor concreto que se entrega al llamar (`25` en `subtotal(25)`). Así la misma función sirve para datos distintos.

## Sintaxis

```js
function subtotal(precio, cantidad) {   // parámetros
  return precio * cantidad;
}
subtotal(25, 3);                        // argumentos: precio = 25, cantidad = 3
```

| Caso | Qué pasa |
|---|---|
| Mismo número de argumentos que de parámetros | Se emparejan por **posición** |
| Faltan argumentos | El parámetro sin valor vale `undefined` |
| Sobran argumentos | Se ignoran |

## Ejemplo mínimo

```js
function subtotal(precio, cantidad) {
  return precio * cantidad;
}
console.log(subtotal(25, 3));
console.log(subtotal(25));
console.log(subtotal(25, 3, 99));
```
Salida: `75`; luego `NaN`, porque `cantidad` es `undefined` y `25 * undefined` no es un número; y otra vez `75`, porque el tercer argumento se ignora.

## Errores encontrados

- Cambiar el orden de los argumentos: se asignan por posición, no por nombre. En `subtotal(3, 25)` el precio es 3.
- Un argumento olvidado no da error: da `NaN` más adelante. Si el dato puede faltar, [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Parametros-Por-Defecto|parámetro por defecto]] o [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Validar-Entradas|validación]].
- Confundir los términos en un test: en `calcularTotal(25, 3)`, 25 y 3 son **argumentos** (pregunta 2 de la autoevaluación del Tema 1).

## Cuándo usarlo frente a alternativas

- Un parámetro por cada dato que cambia entre llamadas; lo que es siempre igual va dentro de la función o como valor por defecto.
- Con muchos datos de un mismo producto, el Tema 4 (objetos) los agrupará en uno solo.

## Preguntas de repaso
En `subtotal(25, 3)`, ¿qué son 25 y 3: parámetros o argumentos?;;Argumentos, los valores concretos de la llamada. Los parámetros son los nombres de la definición (`precio`, `cantidad`)

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Declarar-Y-Llamar-Funciones|Declarar y llamar funciones]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Parametros-Por-Defecto|Parámetros por defecto]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Return|return]]
- Fuente: Tema 1, «Leer la sintaxis», Tema 1, ejemplo 2, Tema 1, ejemplo 3
