---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut04-arrays-funciones-y-objetos-definidos-por-el-usuario
estado: activo
fecha: 2026-11-27
resumen: "Las variables declaradas dentro de una función y sus parámetros son locales: fuera dan ReferenceError; la función sí puede leer las de fuera; para sacar un valor, return"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD4_RA4 Arrays, funciones y objetos definidos por el usuario: Tema 01 «Funciones y programación modular», 2 «Dónde existen los datos» y ejemplo 6"
aliases: ["Ámbito de una función (JavaScript)"]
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

# Ámbito de una función

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/_MOC|UT04 — Arrays, funciones y objetos definidos por el usuario]]

## Concepto

El **ámbito** marca desde dónde se puede usar una variable. Lo que se declara dentro de una función (y sus parámetros) es **local**: existe solo dentro y durante la llamada. Desde dentro sí se leen las variables de fuera (ámbito global o del archivo).

## Sintaxis

```js
const tienda = "TechStock";        // fuera: visible también dentro
function etiqueta(nombre) {        // nombre: local
  const mensaje = tienda + " - " + nombre;   // local
  return mensaje;                  // la forma de sacar el valor
}
```

## Ejemplo mínimo

```js
const tienda = "TechStock";
function etiqueta(nombre) {
  const mensaje = tienda + " - " + nombre;
  return mensaje;
}
console.log(etiqueta("Ratón"));
try {
  console.log(mensaje);
} catch (e) {
  console.log(e.name + ": " + e.message);
}
```
Salida: `TechStock - Ratón` y `ReferenceError: mensaje is not defined`: `mensaje` solo existió dentro de la llamada.

## Errores encontrados

- Usar fuera una variable local: `ReferenceError: x is not defined`. La función debe devolverla con `return` (Tema 1, ejercicio 8).
- "Arreglarlo" declarando la variable fuera y modificándola desde la función: funciona, pero la función deja de ser [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Composicion-De-Funciones|pura]] y cuesta seguir quién cambia qué.

## Cuándo usarlo frente a alternativas

- Variables locales por defecto; leer de fuera solo constantes (`tienda`, un IVA). Lo que cambia entra por [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Parametros-Y-Argumentos|parámetros]] y sale por `return`.
- Es la misma regla que el [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Ambito-De-Bloque|ámbito de bloque]] de `let` y `const`, aplicada al cuerpo de la función.

## Preguntas de repaso
¿Cómo se usa fuera de una función una variable declarada dentro?;;No se puede (ReferenceError): la función la devuelve con `return` y quien llama la guarda (`const m = crearMensaje();`)

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Ambito-De-Bloque|Ámbito de bloque]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Tipos-De-Error|Tipos de error]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Return|return]]
- Fuente: Tema 1, «Dónde existen los datos», Tema 1, ejemplo 6
