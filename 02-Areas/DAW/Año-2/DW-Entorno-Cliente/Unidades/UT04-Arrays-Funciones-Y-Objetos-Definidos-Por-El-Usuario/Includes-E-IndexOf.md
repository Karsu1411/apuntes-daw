---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut04-arrays-funciones-y-objetos-definidos-por-el-usuario
estado: activo
fecha: 2026-11-27
resumen: "a.includes(x) responde true o false; a.indexOf(x) da la primera posición o -1 si no está; distinguen mayúsculas; comprobar el -1 antes de usarlo como índice"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD4_RA4 Arrays, funciones y objetos definidos por el usuario: Tema 02 «Arrays y colecciones», 2 «Buscar información» y ejemplo 8"
aliases: ["includes e indexOf (JavaScript)"]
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

# includes e indexOf

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/_MOC|UT04 — Arrays, funciones y objetos definidos por el usuario]]

## Concepto

Dos métodos para **buscar** un valor en un array sin recorrerlo a mano: `includes` dice **si está**; `indexOf` dice **dónde** (la primera posición) o `-1` si no está. Comparan con igualdad estricta, así que `"ratón"` no es `"Ratón"`.

## Sintaxis

```js
nombres.includes("Ratón");   // true / false
nombres.indexOf("Ratón");    // 1, o -1 si no está

const pos = nombres.indexOf("Monitor");
if (pos !== -1) {
  // aquí pos es un índice válido
}
```

## Ejemplo mínimo

```js
const nombres = ["Teclado", "Ratón", "SSD"];
console.log(nombres.includes("Ratón"), nombres.indexOf("Ratón"));
console.log(nombres.indexOf("Monitor"), nombres.includes("ratón"));
const pos = nombres.indexOf("Monitor");
nombres.splice(pos, 1);
console.log(nombres);
```
Salida: `true 1`, `-1 false` y `[ 'Teclado', 'Ratón' ]`: no se comprobó el `-1` y `splice(-1, 1)` borró el **último** elemento, el SSD, sin dar error.

## Errores encontrados

- Usar el `-1` como índice: `a[-1]` da `undefined` y `splice(-1, 1)` borra el último (errores frecuentes del Tema 2).
- Escribir `if (a.indexOf(x))` para saber si está: el 0 (primera posición) es *falsy* y el -1 es *truthy*. Para eso, `includes`.
- Buscar sin normalizar mayúsculas: `nombres.includes("ratón")` da `false`.

## Cuándo usarlo frente a alternativas

- `includes` para un sí o no; `indexOf` cuando después hay que usar la posición (modificar o borrar).
- Para buscar por una condición (precio mayor que...), el Tema 3 traerá `find`.

## Preguntas de repaso
¿Qué devuelve `indexOf` si no encuentra el valor, y por qué hay que comprobarlo antes de `splice`?;;`-1`; `splice(-1, 1)` no falla: borra el último elemento

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Slice-Y-Splice|slice y splice]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Arrays|Arrays]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Comparacion-Estricta|Comparación estricta]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Truthy-Y-Falsy|Truthy y falsy]]
- Fuente: Tema 2, «Buscar información», Tema 2, ejemplo 8
