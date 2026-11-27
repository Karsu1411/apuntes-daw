---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut02-manejo-del-lenguaje-de-entorno-cliente
estado: activo
fecha: 2026-11-21
resumen: "for (inicio; condición; actualización) repite cuando el número de vueltas se conoce; empezando en 1, i < 5 da 1-4 e i <= 5 da 1-5"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD2_RA2 Manejo del lenguaje de entorno cliente: apuntes «DWEC · UD2 · RA2» (versión ampliada), tema 6"
aliases: ["Bucle for (JavaScript)"]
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

# Bucle for

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/_MOC|UT02 — Manejo del lenguaje de entorno cliente]]

## Concepto

`for` repite un bloque cuando **se conoce el número de vueltas**. Tiene las cuatro partes de todo bucle en una línea: **inicio** (`let i = 1`), **condición** (`i <= 5`, se comprueba antes de cada vuelta), **actualización** (`i++`) y el **cuerpo** entre llaves. Para recorrer un array, también `for (const x of lista)`.

## Sintaxis

```js
for (let i = 1; i <= 5; i++) {
  // cuerpo
}
for (const nota of notas) { /* ... */ }   // recorrer un array
```

## Ejemplo mínimo

```js
let suma = 0;
for (let i = 1; i <= 5; i++) {
  suma += i;
}
console.log(suma);
```
Salida: `15`.

## Errores encontrados

- **Uno de más o de menos:** empezando en 1, `i < 5` da 1-4 y `i <= 5` da 1-5.
- Recorrer un array con `i <= lista.length`: la última vuelta lee `undefined`.

## Cuándo usarlo frente a alternativas

- `for` si se sabe cuántas vueltas; [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Bucle-While|while]] si depende de una condición.

## Preguntas de repaso
Escribe un `for` que sume del 1 al 5 en `suma`;;`let suma = 0; for (let i = 1; i <= 5; i++) { suma += i; }` → 15.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Bucle-While|while]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Acumuladores-Y-Contadores|Acumuladores y contadores]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Bucle-For|Bucle for (Python)]]
