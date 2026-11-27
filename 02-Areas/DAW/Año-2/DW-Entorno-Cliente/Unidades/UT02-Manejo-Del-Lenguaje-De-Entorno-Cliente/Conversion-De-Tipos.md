---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut02-manejo-del-lenguaje-de-entorno-cliente
estado: activo
fecha: 2026-11-21
resumen: "Lo que llega de un formulario es texto: Number() convierte toda la cadena (o da NaN), parseInt y parseFloat leen el número del principio, String() y Boolean() convierten a texto y a booleano"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD2_RA2 Manejo del lenguaje de entorno cliente: apuntes «DWEC · UD2 · RA2» (versión ampliada), tema 4"
aliases: ["Number() y parseInt (JavaScript)"]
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

# Conversión de tipos

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/_MOC|UT02 — Manejo del lenguaje de entorno cliente]]

## Concepto

Lo que llega de un formulario o de la URL es **texto**, y `"25" + 5` es `"255"`. Se convierte **antes** de calcular: `Number()` exige que **toda** la cadena sea un número (si no, `NaN`); `parseInt()` y `parseFloat()` leen el número del **principio** e ignoran lo demás; `String()` pasa a texto y `Boolean()` a booleano ([[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Truthy-Y-Falsy|truthy y falsy]]). Tras convertir, se comprueba [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Valor-NaN|NaN]].

## Sintaxis

| Conversión | Ejemplo | Resultado |
|---|---|---|
| `Number()` | `Number("12")` | `12` |
| `String()` | `String(25)` | `"25"` |
| `Boolean()` | `Boolean(1)` | `true` |
| `parseInt()` | `parseInt("18px")` | `18` |
| `parseFloat()` | `parseFloat("3.14")` | `3.14` |

## Ejemplo mínimo

```js
console.log(parseInt("18px"), Number("18px"), parseFloat("3.14abc"));
console.log(Number("10") + 5, Number(""), Number(" 7 "));
```
Salida: `18 NaN 3.14` y `15 0 7`: ojo, la cadena vacía da 0, no `NaN`.

## Errores encontrados

- **Sumar un dato de formulario sin convertirlo:** `"10" + 5` → `"105"`.
- `Number("")` es `0`: un campo vacío pasa como un cero válido si no se comprueba antes.

## Cuándo usarlo frente a alternativas

- `Number()` para validar que el dato es un número completo; `parseInt`/`parseFloat` para extraer el número de un texto con unidades (`"18px"`).

## Preguntas de repaso
Diferencia entre `Number("18px")` y `parseInt("18px")`;;`Number` exige que todo sea número y da `NaN`; `parseInt` lee el entero del principio y da 18.
¿Qué devuelven `"10" + 5` y `Number("10") + 5`?;;`"105"` (concatena) y `15` (suma).

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Valor-NaN|NaN]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Tipos-De-Datos|Tipos de datos]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Conversion-De-Tipos|Conversión de tipos (Python)]]
