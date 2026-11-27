---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut02-manejo-del-lenguaje-de-entorno-cliente
estado: activo
fecha: 2026-11-21
resumen: "const por defecto (impide reasignar, no congela el valor), let para lo que cambia (contadores, acumuladores) y var solo para reconocerla; nombres en camelCase"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD2_RA2 Manejo del lenguaje de entorno cliente: apuntes «DWEC · UD2 · RA2» (versión ampliada), tema 2"
aliases: ["const y let (JavaScript)"]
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

# const, let y var

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/_MOC|UT02 — Manejo del lenguaje de entorno cliente]]

## Concepto

Las variables se declaran con `const` (por defecto: el nombre no se puede **reasignar**), `let` (para lo que cambia: contadores, acumuladores, estados) o `var` (la forma histórica; reconocerla, no usarla). `const` impide reasignar el nombre, **no** hace el valor "constante": un array declarado con `const` se puede modificar por dentro. Nombres en **camelCase** que expliquen la intención (`precioFinal`, no `x`).

## Sintaxis

```js
const IVA = 0.21;        // no se reasigna
let contador = 0;        // cambia
contador++;
const lista = [1, 2];
lista.push(3);           // vale: no se reasigna, se modifica por dentro
// lista = [];           // TypeError: Assignment to constant variable.
```

## Ejemplo mínimo

```js
const nombre = "Ana";
let visitas = 0;
visitas += 1;
console.log(`${nombre} tiene ${visitas} visita`);
try { nombre = "Luis"; } catch (e) { console.log(e.name + ": " + e.message); }
```
Salida: `Ana tiene 1 visita` y `TypeError: Assignment to constant variable.`

## Errores encontrados

- `const` en un contador que luego se incrementa → `TypeError`.
- Usar `var`: no respeta el [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Ambito-De-Bloque|ámbito de bloque]].

## Cuándo usarlo frente a alternativas

- Empezar siempre con `const`; cambiar a `let` solo si hace falta reasignar.

## Preguntas de repaso
¿Cuándo usar `const`, `let` y `var`?;;`const` por defecto, si no se va a reasignar; `let` para lo que cambia (contadores, acumuladores); `var` es la forma antigua, solo para reconocerla.
¿Qué impide `const` exactamente?;;Reasignar el nombre a otro valor. El valor puede cambiar por dentro (un array con `push`).

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Tipos-De-Datos|Tipos de datos]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Ambito-De-Bloque|Ámbito de bloque]]
