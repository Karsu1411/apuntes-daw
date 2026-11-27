---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut04-arrays-funciones-y-objetos-definidos-por-el-usuario
estado: activo
fecha: 2026-11-27
resumen: "Las que ya trae JavaScript: Number(), Number.isFinite(), Number.isInteger(), Math.round()...; Number(\"doce\") da NaN, que no es una excepción y es de tipo number"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD4_RA4 Arrays, funciones y objetos definidos por el usuario: Tema 01 «Funciones y programación modular», ejemplo 5 y «Validación y funciones puras»"
aliases: ["Funciones predefinidas (JavaScript)"]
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

# Funciones predefinidas

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/_MOC|UT04 — Arrays, funciones y objetos definidos por el usuario]]

## Concepto

Las **funciones predefinidas** vienen con el lenguaje y se usan sin declararlas: conversión (`Number()`), comprobación (`Number.isFinite()`, `Number.isInteger()`) y los métodos de los objetos de la UT03 (`Math.round()`, `texto.trim()`). Una conversión fallida no lanza error: devuelve `NaN`.

## Sintaxis

| Función | Devuelve |
|---|---|
| `Number(valor)` | El número, o `NaN` si no se puede convertir |
| `Number.isFinite(v)` | `true` solo si `v` es de tipo number y finito (no convierte) |
| `Number.isInteger(v)` | `true` si `v` es de tipo number y entero |
| `Math.round(n)` | El entero más cercano |
| `texto.trim()` | El texto sin espacios al principio y al final |

## Ejemplo mínimo

```js
const texto = " 19.6 ";
const numero = Number(texto.trim());
console.log(Math.round(numero));
console.log(Number("doce"));
console.log(typeof NaN);
console.log(Number.isFinite(numero), Number.isFinite("19.6"));
```
Salida: `20`, `NaN`, `number` y `true false`: `Number.isFinite` no convierte el texto, así que con `"19.6"` da `false`.

## Errores encontrados

- Esperar un error al convertir texto no numérico: `Number("doce")` da `NaN` en silencio, y el fallo aparece más adelante. `typeof NaN` es `"number"` (errores frecuentes del Tema 1).
- Confundir `isFinite()` o `isNaN()` globales, que convierten antes (`isNaN("")` es `false`), con `Number.isFinite()` y `Number.isNaN()`, que no.

## Cuándo usarlo frente a alternativas

- Antes de escribir una función propia, comprobar si ya existe una predefinida (CE a del RA4).
- `Number.isFinite` para validar números; `Number.isInteger` cuando además deben ser enteros (stock, unidades). Detalle en [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Objeto-Number|Number]] y [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Valor-NaN|NaN]].

## Preguntas de repaso
¿Qué devuelve `Number.isFinite("19.6")` y por qué?;;`false`: no convierte el texto; solo da `true` con un valor de tipo number finito

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Objeto-Number|Number]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Objeto-Math|Math]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Conversion-De-Tipos|Conversión de tipos]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/Validar-Entradas|Validar entradas]]
- Fuente: Tema 1, ejemplo 5, Tema 1, «Validación y funciones puras»
