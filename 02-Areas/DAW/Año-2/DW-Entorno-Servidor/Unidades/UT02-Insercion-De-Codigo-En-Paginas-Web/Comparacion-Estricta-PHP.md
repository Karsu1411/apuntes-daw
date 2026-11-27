---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut02-insercion-de-codigo-en-paginas-web
estado: activo
fecha: 2026-11-21
resumen: "== compara después de convertir; === exige el mismo tipo; con funciones que pueden devolver 0 o false (strpos) siempre ===; en PHP 8, 0 == \"abc\" es false; str_contains da true o false"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 2 Inserción de código en páginas web (RA2): presentaciones «Radiografía de la web» y «PHP: la mente del camaleón», tabla de operadores del libro, infografía de navegación, ejercicios con soluciones y restaurante"
aliases: ["Comparación estricta (PHP)"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/php, flashcards/dwes]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-codigo]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# == frente a === en PHP

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/_MOC|UT02 — Inserción de código en páginas web]]

## Concepto

`==` compara **después de convertir** los tipos; `===` exige además **el mismo tipo**. Con funciones que pueden devolver `0` o `false` hay que usar `===`: `strpos("hola", "h")` devuelve `0` (la posición) y `strpos("hola", "z")` devuelve `false`; con `== false` los dos parecen fallo. PHP 8 añade `str_contains()`, que devuelve directamente `true` o `false`.

## Sintaxis

| Comparación | `==` | `===` |
|---|---|---|
| `123` y `"123"` | `true` | `false` |
| `false` y `0` | `true` | `false` |
| `0` y `"abc"` | `false` (desde PHP 8) | `false` |

## Ejemplo mínimo

```php
<?php
var_dump(123 == "123", 123 === "123");
var_dump(strpos("hola", "h") == false, strpos("hola", "h") === false);
var_dump(str_contains("hola", "h"), 0 == "abc");
```
Salida: `true false`, `true false` y `true false`.

## Errores encontrados

- **`strpos(...) == false`:** si el texto está en la posición 0, da `true` como si no estuviera.
- Esperar que `0 == "abc"` sea `true` (lo era antes de PHP 8).

## Cuándo usarlo frente a alternativas

- Siempre `===` y `!==`, salvo que se quiera la conversión a propósito.

## Preguntas de repaso
¿Por qué `strpos($cadena, "h") == false` es un error?;;Porque si "h" está en la posición 0, devuelve 0, y `0 == false` es verdadero. Hay que usar `=== false` (o `str_contains`).
Diferencia entre `==` y `===`;;`==` compara tras convertir los tipos; `===` exige el mismo tipo y el mismo valor.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/Tipos-Y-Coercion-PHP|Tipos y coerción]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Comparacion-Estricta|Comparación estricta (JavaScript)]]
