---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut02-manejo-del-lenguaje-de-entorno-cliente
estado: activo
fecha: 2026-11-21
resumen: "condicion ? valorSiVerdadero : valorSiFalso es una decisión simple que produce un valor, para asignarlo o mostrarlo"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD2_RA2 Manejo del lenguaje de entorno cliente: apuntes «DWEC · UD2 · RA2» (versión ampliada), tema 5"
aliases: ["Ternario (JavaScript)"]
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

# Operador ternario

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/_MOC|UT02 — Manejo del lenguaje de entorno cliente]]

## Concepto

El **ternario** `condición ? valorSiVerdadero : valorSiFalso` es una decisión simple que **produce un valor**: es una expresión, así que se puede asignar o meter en un `console.log`.

## Sintaxis

```js
const tipo = edad >= 18 ? "Mayor de edad" : "Menor";
```

## Ejemplo mínimo

```js
const stock = 0;
console.log(`Estado: ${stock > 0 ? "Disponible" : "Agotado"}`);
```
Salida: `Estado: Agotado`.

## Errores encontrados

- Ternarios anidados largos: ilegibles; para más de dos caminos, `if / else if`.
- Usarlo para ejecutar acciones (`ok ? enviar() : avisar()`) en vez de para producir un valor.

## Cuándo usarlo frente a alternativas

- Elegir entre dos valores; para ejecutar bloques de código, `if/else`.

## Preguntas de repaso
Escribe con un ternario: `tipo` vale "Mayor" si `edad >= 18` y "Menor" si no;;`const tipo = edad >= 18 ? "Mayor" : "Menor";`

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Sentencia-If-Else|if / else]]
