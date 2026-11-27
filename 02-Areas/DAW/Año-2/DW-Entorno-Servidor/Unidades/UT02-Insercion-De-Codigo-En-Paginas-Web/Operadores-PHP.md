---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut02-insercion-de-codigo-en-paginas-web
estado: activo
fecha: 2026-11-21
resumen: "Aritméticos (+ - * / % **), asignación (= += .= ...), incremento ($i++ devuelve y suma; ++$i suma y devuelve), lógicos (&& || ! xor), ternario y ?? (primer valor no nulo)"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 2 Inserción de código en páginas web (RA2): presentaciones «Radiografía de la web» y «PHP: la mente del camaleón», tabla de operadores del libro, infografía de navegación, ejercicios con soluciones y restaurante"
aliases: ["Operadores (PHP)"]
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

# Operadores de PHP

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/_MOC|UT02 — Inserción de código en páginas web]]

## Concepto

PHP tiene los operadores habituales y algunos propios: **`.`** concatena y **`.=`** concatena y asigna; **`??`** devuelve el primer valor que **no sea `null`** (ideal para `$_GET['x'] ?? 'por defecto'`); `$i++` devuelve el valor y luego suma, `++$i` suma y devuelve; los lógicos admiten `&&`/`and`, `||`/`or`, `xor` y `!`.

## Sintaxis

| Tipo | Operadores |
|---|---|
| Aritméticos | `+ - * /`, `%` (resto), `**` (potencia) |
| Comparación | `==`, `===`, `!=` o `<>`, `!==`, `< <= > >=`, `??` |
| Lógicos | `&&` o `and`, `\|\|` o `or`, `xor`, `!` |
| Asignación | `=`, `+=`, `-=`, `*=`, `/=`, `.=`, `=&` (por referencia) |
| Incremento | `$i++`, `++$i`, `$i--`, `--$i` |
| Ternario | `$r = ($n % 2 === 0) ? "Par" : "Impar";` |

## Ejemplo mínimo

```php
<?php
$i = 5;
echo $i++, " ", $i, " ", ++$i, "\n";
$texto = "Hola";
$texto .= " mundo";
echo $texto, " · ", $sinDefinir ?? "valor por defecto", "\n";
```
Salida: `5 6 7` y `Hola mundo · valor por defecto`.

## Errores encontrados

- La tabla del libro imprime los desplazamientos de bits como `»` y `«` y al revés: son `<<` (izquierda) y `>>` (derecha).
- `+` para concatenar (de JavaScript): en PHP 8, `TypeError` con texto no numérico.

## Cuándo usarlo frente a alternativas

- `??` para leer parámetros opcionales sin avisos; ternario para elegir entre dos valores.

## Preguntas de repaso
Diferencia entre `$i++` y `++$i`;;`$i++` devuelve el valor y luego suma 1; `++$i` suma 1 y devuelve el valor nuevo.
¿Qué devuelve `$a ?? $b ?? 'x'`?;;El primer valor que no sea null, empezando por la izquierda.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/Comparacion-Estricta-PHP|Comparación estricta]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/Tipos-Y-Coercion-PHP|Tipos y coerción]]
