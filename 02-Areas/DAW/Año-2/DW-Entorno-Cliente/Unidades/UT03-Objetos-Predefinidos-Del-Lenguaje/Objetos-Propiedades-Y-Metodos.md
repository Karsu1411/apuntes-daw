---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut03-objetos-predefinidos-del-lenguaje
estado: activo
fecha: 2026-11-21
resumen: "Un objeto agrupa datos (propiedades, objeto.propiedad) y capacidades (métodos, objeto.metodo()); los paréntesis distinguen una llamada de una lectura; en RA3 se usan objetos que ya existen"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD3_RA3 Objetos predefinidos del lenguaje: apuntes interactivos «DWEC · UD3 · RA3», tema 1"
aliases: ["Objetos predefinidos (JavaScript)"]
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

# Objetos, propiedades y métodos

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/_MOC|UT03 — Objetos predefinidos del lenguaje]]

## Concepto

Un **objeto** agrupa **información** y **operaciones** relacionadas: la información se consulta con **propiedades** (`objeto.propiedad`) y las operaciones se ejecutan con **métodos** (`objeto.metodo()`). El punto significa "accede a algo de ese objeto" y los **paréntesis** distinguen una llamada a método de una lectura de propiedad. En RA3 se usan objetos **predefinidos** (los trae JavaScript o el navegador); crear objetos propios es de RA4.

## Sintaxis

```js
const curso = "Desarrollo Web";
curso.length          // propiedad: 14
curso.toUpperCase()   // método: "DESARROLLO WEB"
```

## Ejemplo mínimo

```js
const texto = "dwec";
console.log(texto.length, texto.toUpperCase(), Math.round(8.7));
```
Salida: `4 DWEC 9`.

## Errores encontrados

- `texto.length()` → `TypeError: texto.length is not a function`: `length` es una propiedad, sin paréntesis.
- `texto.toUpperCase` sin paréntesis: devuelve la función, no la ejecuta.

## Cuándo usarlo frente a alternativas

- Antes de programar algo a mano, buscar si un objeto predefinido ya lo hace (MDN).

## Preguntas de repaso
En `texto.length` y `texto.toUpperCase()`, ¿qué es cada uno?;;`length` es una propiedad (dato, sin paréntesis); `toUpperCase()` es un método (operación, con paréntesis).

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Objeto-String|String]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Objeto-Math|Math]]
- Fuente: apuntes de la UD3, «Qué significa “objeto” en esta unidad»
