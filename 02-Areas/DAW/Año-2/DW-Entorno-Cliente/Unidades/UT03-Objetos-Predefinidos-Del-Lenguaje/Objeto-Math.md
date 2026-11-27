---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut03-objetos-predefinidos-del-lenguaje
estado: activo
fecha: 2026-11-21
resumen: "Math.round, floor y ceil redondean; max y min dan el mayor y el menor; Math.random() da 0 <= x < 1, y Math.floor(Math.random() * n) + 1 un entero de 1 a n"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD3_RA3 Objetos predefinidos del lenguaje: apuntes interactivos «DWEC · UD3 · RA3», tema 2.3"
aliases: ["Math (JavaScript)"]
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

# Math

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/_MOC|UT03 — Objetos predefinidos del lenguaje]]

## Concepto

`Math` es un objeto con utilidades de cálculo; no se crea con `new`, se usa directamente. Redondeo: `round` (al más cercano), `floor` (hacia abajo), `ceil` (hacia arriba). `max` y `min` dan el mayor y el menor. `random()` da un decimal **0 ≤ x < 1**.

## Sintaxis

```js
Math.round(8.6)    // 9
Math.floor(8.9)    // 8
Math.ceil(8.1)     // 9
Math.max(4, 8, 2)  // 8
Math.min(4, 8, 2)  // 2
Math.random()      // 0 <= x < 1
const dado = Math.floor(Math.random() * 6) + 1;   // 1 a 6
```

## Ejemplo mínimo

```js
const tiradas = [];
for (let i = 0; i < 1000; i++) tiradas.push(Math.floor(Math.random() * 6) + 1);
console.log(Math.min(...tiradas), Math.max(...tiradas));
```
Salida: `1 6`. Se multiplica por 6 (0 a 5,99…), `floor` deja 0 a 5 y `+ 1` da 1 a 6.

## Errores encontrados

- `Math.round(Math.random() * 6)`: da de 0 a 6 y los extremos salen la mitad de veces.
- `Math.max(lista)` con un array: `NaN`; hace falta `Math.max(...lista)`.
- Leer `Math.round(19.6)` como 19 (redondea al más cercano: 20) o equivocar el rango de `Math.floor(Math.random() * 5) + 1`: da enteros de 1 a 5. (laboratorio, 2)

## Cuándo usarlo frente a alternativas

- `floor` para enteros aleatorios y divisiones enteras; `round` para presentar; `toFixed` si hacen falta decimales en texto.

## Preguntas de repaso
Escribe un entero aleatorio de 1 a 6;;`Math.floor(Math.random() * 6) + 1`

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Objeto-Number|Number]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Objeto-Date|Date]]
- Fuente: apuntes de la UD3, «2.3 Math · cálculos frecuentes»
- Laboratorio del aula: experimento 2
