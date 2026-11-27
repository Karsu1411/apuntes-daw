---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut02-manejo-del-lenguaje-de-entorno-cliente
estado: activo
fecha: 2026-11-21
resumen: "Un contador suma o resta una unidad por vuelta; un acumulador guarda un resultado parcial; los dos se inicializan fuera del bucle"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD2_RA2 Manejo del lenguaje de entorno cliente: apuntes «DWEC · UD2 · RA2» (versión ampliada), tema 6"
aliases: ["Acumuladores (JavaScript)"]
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

# Acumuladores y contadores

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/_MOC|UT02 — Manejo del lenguaje de entorno cliente]]

## Concepto

Un **contador** suma o resta **una unidad** por vuelta (cuántos aprobados, cuántos intentos). Un **acumulador** va guardando un **resultado parcial** (una suma, un total, un texto que crece). Los dos se **inicializan fuera** del bucle y se actualizan dentro.

## Sintaxis

```js
let aprobados = 0;   // contador
let suma = 0;        // acumulador
for (const nota of notas) {
  suma += nota;
  if (nota >= 5) aprobados++;
}
```

## Ejemplo mínimo

```js
const notas = [7, 3, 8, 4, 6];
let suma = 0;
let aprobados = 0;
for (const nota of notas) {
  suma += nota;
  if (nota >= 5) aprobados++;
}
console.log("Media:", suma / notas.length, "· aprobados:", aprobados);
```
Salida: `Media: 5.6 · aprobados: 3`.

## Errores encontrados

- Inicializar dentro del bucle: se reinicia en cada vuelta y al final solo queda la última.
- Olvidar inicializar (`let suma;`): `undefined + 7` es `NaN`.

## Cuándo usarlo frente a alternativas

- Contador para "cuántos"; acumulador para "cuánto en total".

## Preguntas de repaso
Diferencia entre contador y acumulador;;El contador suma o resta una unidad por vuelta; el acumulador va guardando un resultado parcial (una suma, un total).

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Bucle-For|for]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Ambito-De-Bloque|Ámbito de bloque]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Acumuladores-Y-Contadores|Acumuladores y contadores (Python)]]
