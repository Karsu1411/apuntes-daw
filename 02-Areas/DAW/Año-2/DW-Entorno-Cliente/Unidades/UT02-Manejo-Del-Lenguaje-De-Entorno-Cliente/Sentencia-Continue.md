---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut02-manejo-del-lenguaje-de-entorno-cliente
estado: activo
fecha: 2026-11-21
resumen: "continue salta el resto de la vuelta actual y pasa a la siguiente; en un while, cuidado de que la actualización no quede después"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD2_RA2 Manejo del lenguaje de entorno cliente: apuntes «DWEC · UD2 · RA2» (versión ampliada), tema 6"
aliases: ["continue (JavaScript)"]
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

# continue

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/_MOC|UT02 — Manejo del lenguaje de entorno cliente]]

## Concepto

`continue` se salta **el resto de la vuelta actual** y pasa a la siguiente. Sirve para filtrar: "si este no me interesa, siguiente".

## Sintaxis

```js
for (let i = 1; i <= 6; i++) {
  if (i % 2 === 0) continue;   // los pares se saltan
  console.log(i);
}
```

## Ejemplo mínimo

```js
const datos = ["8", "x", "5", "", "3"];
let suma = 0;
for (const d of datos) {
  const n = Number(d);
  if (d === "" || Number.isNaN(n)) continue;   // se ignoran los no válidos
  suma += n;
}
console.log(suma);
```
Salida: `16`.

## Errores encontrados

- En un `while`, poner el `i++` **después** del `continue`: esa vuelta no actualiza y el bucle se vuelve infinito.

## Cuándo usarlo frente a alternativas

- Para descartar casos al principio de la vuelta; si el filtro es sencillo, un `if` alrededor también vale.

## Preguntas de repaso
¿Qué peligro tiene `continue` en un `while`?;;Si la actualización (`i++`) va después del `continue`, esa vuelta no se actualiza y el bucle puede volverse infinito.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Sentencia-Break|break]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Bucle-While|while]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Sentencia-Continue|continue (Python)]]
