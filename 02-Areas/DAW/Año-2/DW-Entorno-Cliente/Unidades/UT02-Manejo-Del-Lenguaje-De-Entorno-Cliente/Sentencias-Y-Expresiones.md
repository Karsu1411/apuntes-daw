---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut02-manejo-del-lenguaje-de-entorno-cliente
estado: activo
fecha: 2026-11-21
resumen: "Una sentencia es una instrucción completa; una expresión es una combinación que produce un valor: en const total = 10 + 5; la sentencia es la línea y 10 + 5 la expresión"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD2_RA2 Manejo del lenguaje de entorno cliente: apuntes «DWEC · UD2 · RA2» (versión ampliada), tema 1"
aliases: ["Sentencias (JavaScript)"]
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

# Sentencias y expresiones

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/_MOC|UT02 — Manejo del lenguaje de entorno cliente]]

## Concepto

Una **sentencia** es una instrucción completa (declarar, asignar, llamar, decidir); suele terminar en `;`. Una **expresión** es una combinación que **produce un valor**. Las expresiones van dentro de las sentencias. En el entorno de clase, VS Code sirve para escribir, el navegador ejecuta y Console sirve para observar.

## Sintaxis

```js
const total = 10 + 5;     // sentencia; 10 + 5 es una expresión
console.log(total * 2);   // sentencia; total * 2 es una expresión
```

## Ejemplo mínimo

```js
const precio = 4;
const unidades = 3;
const total = precio * unidades;   // la expresión vale 12
console.log(`Total: ${total} €`);
```
Salida: `Total: 12 €`.

## Errores encontrados

- Escribir una expresión suelta esperando que se vea: `total * 2;` calcula pero no muestra nada; hace falta `console.log()`.

## Cuándo usarlo frente a alternativas

- Para leer código: cada línea es una sentencia; dentro, buscar qué expresiones producen valores.

## Preguntas de repaso
Diferencia entre sentencia y expresión;;Una sentencia es una instrucción completa; una expresión es una combinación que produce un valor (en `const total = 10 + 5;`, `10 + 5` es la expresión).

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Comentarios|Comentarios]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Tipos-De-Error|Tipos de error]]
