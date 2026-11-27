---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut02-manejo-del-lenguaje-de-entorno-cliente
estado: activo
fecha: 2026-11-21
resumen: "do { } while (condición) ejecuta primero y comprueba después, así que se ejecuta al menos una vez"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD2_RA2 Manejo del lenguaje de entorno cliente: apuntes «DWEC · UD2 · RA2» (versión ampliada), tema 6"
aliases: ["do while (JavaScript)"]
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

# Bucle do...while

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/_MOC|UT02 — Manejo del lenguaje de entorno cliente]]

## Concepto

`do...while` ejecuta el cuerpo **y luego** comprueba la condición: se ejecuta **al menos una vez**. Útil cuando hay que hacer algo antes de poder decidir si repetir (pedir un dato y repetir si no vale).

## Sintaxis

```js
do {
  // se ejecuta al menos una vez
} while (condicion);   // ojo al ; final
```

## Ejemplo mínimo

```js
const entradas = ["abc", "-2", "7"];
let i = 0;
let n;
do {
  n = Number(entradas[i]);
  i++;
} while (Number.isNaN(n) || n < 0);
console.log("Válido:", n, "tras", i, "intentos");
```
Salida: `Válido: 7 tras 3 intentos`.

## Errores encontrados

- Usarlo cuando el cuerpo no debe ejecutarse si la condición ya es falsa: ahí va `while`.

## Cuándo usarlo frente a alternativas

- "Hacer y luego comprobar" (validar una entrada); en el resto, `for` o `while`.

## Preguntas de repaso
Diferencia entre `while` y `do...while`;;`while` comprueba antes y puede no ejecutarse; `do...while` ejecuta y luego comprueba, así que se ejecuta al menos una vez.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Bucle-While|while]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Bucle-For|for]]
