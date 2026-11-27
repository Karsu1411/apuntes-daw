---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut02-insercion-de-codigo-en-paginas-web
estado: activo
fecha: 2026-11-21
resumen: "string, int, float, bool, array y null; PHP convierte solo: + fuerza números, . fuerza texto, true se imprime \"1\" y false nada; var_dump() muestra tipo y valor"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 2 Inserción de código en páginas web (RA2): presentaciones «Radiografía de la web» y «PHP: la mente del camaleón», tabla de operadores del libro, infografía de navegación, ejercicios con soluciones y restaurante"
aliases: ["Tipos y coerción (PHP)"]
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

# Tipos y coerción en PHP

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/_MOC|UT02 — Inserción de código en páginas web]]

## Concepto

Tipos: `string`, `int`, `float`, `bool`, `array` y `null`. PHP **convierte tipos solo** según la operación: **`+`** (y `- * /`) fuerza **números**; **`.`** fuerza **texto**. Al imprimir un booleano, `true` sale `"1"` y `false` **nada**. `var_dump()` muestra tipo y valor: útil cuando algo "no imprime nada".

## Sintaxis

| Operación | Convierte a | Ejemplo | Resultado |
|---|---|---|---|
| `+ - * /` | Número | `"27" + 15` | `42` |
| `.` | Texto | `"Sam" . 25` | `"Sam25"` |
| Imprimir un booleano | Texto | `echo true; echo false;` | `"1"` y `""` |

## Ejemplo mínimo

```php
<?php
var_dump("27" + 15);
var_dump("Sam" . 25);
echo "[", true, "][", false, "]\n";
```
Salida: `int(42)`, `string(5) "Sam25"` y `[1][]`.

## Errores encontrados

- **`"Sam" + 25`:** el material dice que da 25 sin error; en PHP 8 es `TypeError: Unsupported operand types` (comprobado con PHP 8.0.30 el 2026-10-27). Con texto que empieza por número (`"25abc" + 1`) da 26 y un aviso.
- Depurar con `echo` un `false` o un `null`: no sale nada; se usa `var_dump`.

## Cuándo usarlo frente a alternativas

- Convertir explícitamente lo que llega de formularios (`(float)`, `(int)` o `filter_input`) en lugar de fiarse de la coerción.

## Preguntas de repaso
¿Qué devuelve `"27" + 15` y qué devuelve `"Sam" . 25`?;;`42` (el `+` convierte a número) y `"Sam25"` (el `.` convierte a texto).
¿Qué se imprime con `echo true;` y con `echo false;`?;;"1" y nada (cadena vacía).

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/Comparacion-Estricta-PHP|Comparación estricta]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/Operadores-PHP|Operadores]]
