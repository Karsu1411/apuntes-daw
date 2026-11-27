---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut03-objetos-predefinidos-del-lenguaje
estado: activo
fecha: 2026-11-21
resumen: "toFixed(n) da un texto con n decimales; Number.isInteger() y Number.isNaN() comprueban; toFixed devuelve string, no number"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD3_RA3 Objetos predefinidos del lenguaje: apuntes interactivos «DWEC · UD3 · RA3», tema 2.2"
aliases: ["Number (JavaScript)"]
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

# Number

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/_MOC|UT03 — Objetos predefinidos del lenguaje]]

## Concepto

El objeto `Number` y los métodos de los números ayudan a presentar y comprobar valores: `toFixed(n)` da una **representación textual** con `n` decimales (devuelve un **string**); `Number.isInteger()` dice si es entero y `Number.isNaN()` si es `NaN`.

## Sintaxis

```js
const precio = 19.956;
precio.toFixed(2)            // "19.96" (string)
Number.isInteger(precio)     // false
Number.isNaN(Number("hola")) // true
```

## Ejemplo mínimo

```js
const precio = 19.956;
const texto = precio.toFixed(2);
console.log(texto, typeof texto, texto + 1, Number(texto) + 1);
```
Salida: `19.96 string 19.961 20.96`.

## Errores encontrados

- Seguir calculando con el resultado de `toFixed`: es texto y `+` concatena. `toFixed` solo para mostrar.
- Creer que `Number("diecinueve")` lanza una excepción: devuelve `NaN` y la ejecución sigue. Se comprueba con `typeof` o `Number.isNaN`. (laboratorio, 1)

## Cuándo usarlo frente a alternativas

- `toFixed` al final, para presentar; `Number.isInteger` y `Number.isNaN` para validar entradas.

## Preguntas de repaso
¿Qué tipo devuelve `toFixed(2)` y qué consecuencia tiene?;;Un string: si se sigue sumando, `+` concatena. Solo se usa para mostrar.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Objeto-Math|Math]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Valor-NaN|NaN (UT02)]]
- Fuente: apuntes de la UD3, «2.2 Number · trabajar con valores numéricos»
- Laboratorio del aula: experimento 1
