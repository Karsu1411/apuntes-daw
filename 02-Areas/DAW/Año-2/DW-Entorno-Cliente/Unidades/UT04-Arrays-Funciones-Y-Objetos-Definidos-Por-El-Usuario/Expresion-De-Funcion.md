---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut04-arrays-funciones-y-objetos-definidos-por-el-usuario
estado: activo
fecha: 2026-11-27
resumen: "const f = function (a) { return a * 2; }; guarda una función anónima en una variable; a diferencia de la declaración, no se puede llamar antes de esa línea"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD4_RA4 Arrays, funciones y objetos definidos por el usuario: Tema 01 «Funciones y programación modular», 2 «Diferentes maneras de escribir funciones» y ejemplo 9"
aliases: ["Expresión de función (JavaScript)"]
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

# Expresión de función

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/_MOC|UT04 — Arrays, funciones y objetos definidos por el usuario]]

## Concepto

Una **expresión de función** crea la función como un valor y la guarda en una variable; la función suele ser **anónima** (sin nombre propio). Se llama igual que una declarada: `variable(argumentos)`.

## Sintaxis

```js
const calcularDescuento = function (precio, porcentaje) {
  return precio * porcentaje / 100;
};                                   // punto y coma: es una asignación
calcularDescuento(100, 15);          // 15
```

## Ejemplo mínimo

```js
console.log(doble(4));
function doble(n) {
  return n * 2;
}

try {
  console.log(triple(4));
} catch (e) {
  console.log(e.name);
}
const triple = function (n) {
  return n * 3;
};
console.log(triple(4));
```
Salida: `8`, `ReferenceError` y `12`. La declaración `doble` se puede usar antes de su línea (JavaScript la prepara al cargar: *hoisting*); la expresión guardada en `const` no existe hasta que se ejecuta su línea. La comparación es ampliación propia: el material solo presenta la forma.

## Errores encontrados

- Llamarla antes de definirla: `ReferenceError: Cannot access 'triple' before initialization`.
- Escribir `const f = function () {...}` y olvidar que `f` es una constante: no se puede reasignar a otra función.

## Cuándo usarlo frente a alternativas

- Cuando la función se trata como un dato: guardarla en una variable para pasarla como [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Callbacks|callback]]. Para una operación breve, mejor [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Funciones-Flecha|flecha]]; para una función principal con nombre, [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Declarar-Y-Llamar-Funciones|declaración]].

## Preguntas de repaso
¿Se puede llamar a `const f = function () {...}` antes de esa línea?;;No: ReferenceError, la constante aún no existe. Una declaración `function f()` sí, porque se prepara antes (hoisting)

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Declarar-Y-Llamar-Funciones|Declarar y llamar funciones]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Funciones-Flecha|Funciones flecha]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Callbacks|Callbacks]]
- Fuente: Tema 1, «Diferentes maneras de escribir funciones», Tema 1, ejemplo 9, Tema 1, chuleta
