---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut04-arrays-funciones-y-objetos-definidos-por-el-usuario
estado: activo
fecha: 2026-11-27
resumen: "function nombre(params) { cuerpo } prepara la función y no ejecuta nada; nombre() la invoca; nombre sin paréntesis es solo una referencia"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD4_RA4 Arrays, funciones y objetos definidos por el usuario: Tema 01 «Funciones y programación modular», 2 «Leer la sintaxis» y ejemplo 1"
aliases: ["Declarar y llamar funciones (JavaScript)"]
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

# Declarar y llamar funciones

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/_MOC|UT04 — Arrays, funciones y objetos definidos por el usuario]]

## Concepto

Una **función** da nombre a un grupo de instrucciones para reutilizarlo tantas veces como haga falta, en vez de repetir el código: es la base de la **programación modular**. **Declararla** la prepara, pero no ejecuta su cuerpo; lo ejecuta cada **invocación** (el nombre seguido de paréntesis).

## Sintaxis

```js
function nombre(parametro1, parametro2) {
  // cuerpo
  return resultado;          // opcional
}

nombre(argumento1, argumento2);   // invocación: ejecuta el cuerpo
nombre;                           // referencia: no ejecuta nada
```

## Ejemplo mínimo

```js
function saludar() {
  console.log("¡Bienvenido a TechStock!");
}
saludar();
saludar();
console.log(typeof saludar);
```
Salida: La declaración no imprime nada; cada `saludar()` ejecuta el cuerpo, así que el mensaje sale dos veces. Una función es un valor más: `typeof` da `"function"`.

## Errores encontrados

- Olvidar los paréntesis: `saludar;` no da error ni hace nada, porque solo nombra la función. Para ejecutarla, `saludar()`.
- Pensar que declarar ejecuta: hasta la primera llamada no pasa nada (traza del Tema 1, apartado 3, paso 1).

## Cuándo usarlo frente a alternativas

- Frente a copiar el mismo cálculo varias veces: una función deja un solo sitio que corregir y un nombre que explica qué hace.
- Declaración frente a [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Expresion-De-Funcion|expresión de función]] o [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Funciones-Flecha|flecha]]: la declaración se puede llamar antes de su línea; para funciones con nombre propio es la forma más clara.

## Preguntas de repaso
¿Qué diferencia hay entre `saludar` y `saludar()`?;;`saludar` es la referencia a la función y no la ejecuta; `saludar()` la invoca y ejecuta su cuerpo

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Parametros-Y-Argumentos|Parámetros y argumentos]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Return|return]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Composicion-De-Funciones|Componer funciones]]
- Fuente: Tema 1, «¿Qué problema resuelve una función?», Tema 1, «Leer la sintaxis», Tema 1, ejemplo 1
